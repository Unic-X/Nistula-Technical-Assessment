-- DATABASE SCHEMA

-- -------------------------------------------------------------
-- 1. GUESTS
-- One record per guest, regardless of channel.
-- channel_ids is a JSONB array storing external IDs per channel
-- e.g. {"whatsapp": "+91XXXXXXXX", "email": "g@hotel.com"}
-- TODO: promote to a table if need of indexing on individual channel IDs at scale.
-- -------------------------------------------------------------
CREATE TABLE guests (
    id           UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name         TEXT,
    email        TEXT UNIQUE,
    phone        TEXT UNIQUE,
    channel_ids  JSONB NOT NULL DEFAULT '{}',  -- {"whatsapp": "...", "instagram": "..."}
    notes        TEXT,                          -- freeform agent notes
    created_at   TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at   TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_guests_email   ON guests (email);
CREATE INDEX idx_guests_phone   ON guests (phone);
CREATE INDEX idx_guests_channel ON guests USING GIN (channel_ids);


-- -------------------------------------------------------------
-- 2. RESERVATIONS
-- Linked to a guest. A guest can have multiple reservations.
-- property_id is a string key pointing to your PMS — we don't
-- own that data, just reference it.
-- -------------------------------------------------------------
CREATE TABLE reservations (
    id           UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    guest_id     UUID NOT NULL REFERENCES guests (id) ON DELETE CASCADE,
    property_id  TEXT NOT NULL,       -- external PMS reference
    pms_ref      TEXT,                -- PMS booking code
    check_in     DATE,
    check_out    DATE,
    room_type    TEXT,
    status       TEXT NOT NULL DEFAULT 'confirmed'
                     CHECK (status IN ('confirmed','checked_in','checked_out','cancelled')),
    created_at   TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_reservations_guest ON reservations (guest_id);


-- -------------------------------------------------------------
-- 3. CONVERSATIONS
-- Groups messages into a thread per guest per channel.
-- A guest can have one open conversation per channel at a time
-- (enforced at app level, not DB level, for flexibility).
-- reservation_id is nullable — pre-arrival messages won't have
-- a reservation yet.
-- -------------------------------------------------------------
CREATE TABLE conversations (
    id               UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    guest_id         UUID NOT NULL REFERENCES guests (id) ON DELETE CASCADE,
    reservation_id   UUID REFERENCES reservations (id) ON DELETE SET NULL,
    channel          TEXT NOT NULL
                         CHECK (channel IN ('whatsapp','email','sms','instagram','web_chat','voice')),
    status           TEXT NOT NULL DEFAULT 'open'
                         CHECK (status IN ('open','resolved','snoozed')),
    assigned_agent   UUID,           -- FK to your agents/users table
    created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
    last_message_at  TIMESTAMPTZ
);

CREATE INDEX idx_conv_guest        ON conversations (guest_id);
CREATE INDEX idx_conv_reservation  ON conversations (reservation_id);
CREATE INDEX idx_conv_status       ON conversations (status, last_message_at DESC);


-- -------------------------------------------------------------
-- 4. MESSAGES
-- All messages across all channels in one table.
--
-- ai_status tracks the message lifecycle:
--   'none'        — human-written, no AI involvement
--   'ai_drafted'  — AI wrote it, agent hasn't touched it
--   'agent_edited'— AI drafted, human agent modified before sending
--   'auto_sent'   — AI drafted and sent without agent review
--
-- ai_confidence and ai_query_type are only populated on
-- inbound messages (direction = 'inbound') where the AI
-- has classified/scored the message.
-- -------------------------------------------------------------
CREATE TABLE messages (
    id               UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id  UUID NOT NULL REFERENCES conversations (id) ON DELETE CASCADE,

    -- routing
    direction        TEXT NOT NULL CHECK (direction IN ('inbound', 'outbound')),
    channel          TEXT NOT NULL,   -- denormalised from conversation for fast queries

    -- content
    body             TEXT NOT NULL,
    media_urls       JSONB,           -- array of attachment URLs if any

    -- AI provenance (outbound)
    ai_status        TEXT NOT NULL DEFAULT 'none'
                         CHECK (ai_status IN ('none','ai_drafted','agent_edited','auto_sent')),

    -- AI analysis (inbound)
    ai_confidence    NUMERIC(4,3)     CHECK (ai_confidence BETWEEN 0 AND 1),
    ai_query_type    TEXT,            -- e.g. 'check_in_query', 'complaint', 'amenity_request'
    ai_raw_output    JSONB,           -- full AI response payload for debugging

    -- delivery
    external_msg_id  TEXT,            -- ID from WhatsApp / email provider etc.
    sent_at          TIMESTAMPTZ NOT NULL DEFAULT now(),
    delivered_at     TIMESTAMPTZ,
    read_at          TIMESTAMPTZ
);

CREATE INDEX idx_messages_conversation ON messages (conversation_id, sent_at DESC);
CREATE INDEX idx_messages_ai_status    ON messages (ai_status) WHERE direction = 'outbound';
CREATE INDEX idx_messages_query_type   ON messages (ai_query_type) WHERE direction = 'inbound';