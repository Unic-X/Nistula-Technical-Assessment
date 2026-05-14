**Scenario:**  
At 3am, a guest at Villa B1 sends a WhatsApp message:  
*"There is no hot water and we have guests arriving for breakfast in 4 hours. This is unacceptable. I want a refund for tonight."*

---

### Question A : The Immediate Response

**What should the AI reply right now at 3am? Write the actual message.**  
**Explain in 2-3 lines why you chose this wording.**

**Suggested AI Reply:**  

> Sorry to hear that, Mr. Sharma. No hot water is unacceptable. I've alerted the caretaker, and someone will be there as soon as possible to fix the issue. If it can't be resolved, I can offer an alternative villa. Please let me know your preference

**Why this wording?**

- Communicates immediate action: Maintenance is already on the way, not just "will try"
- Acknowledges the refund demand and clearly sets expectations
- Concise and clear ideal for a 3am WhatsApp message

---

### Question B : The System Design

**Beyond sending a message, what else should the platform do? Describe the complete system response What gets triggered, Who gets notified What gets logged, What happens if no human responds within 30 minutes**

**System Response Flow:**

1. **Create Incident:** Log a high-priority ticket tagged "hot water" and "Villa B1".
2. **Notify Staff:** Send SMS or push notifications to the on-call maintenance technician and property manager. Log the complaint timestamp, guest details, and issue classification in the incident database.
3. **Follow-up:** Add guest to an automated follow-up queue with a check-in at 3:30am.
4. **Escalation (if no human responds within 30 minutes):**
  - Notify senior management by phone call (via On-Call tools like TaskCall)
    - Offer guest a partial refund or room upgrade automatically, if possible
    - Flag Villa B1 for immediate inspection at 7am
    - Send a critical alert to the operations director
5. **Track Metrics:** Monitor response times and trigger a post-incident review.

---

### Question C : The Learning

**Suppose this is the third similar complaint about hot water at Villa B1 in two months. What should the system do about this pattern? How would you prevent a fourth incident?**

**Recommended Improvements:**

1. Automatically flag Villa B1 as high-risk for maintenance alerts.
2. Prevent guest check-in during routine maintenance windows (e.g., 7am–10am), especially for Villa B1.
3. Send a detailed maintenance report and recommendations to the property manager.
4. Schedule Villa B1 for high priority inspection within the next 24 hours.
5. Maintain a maintenance history log to proactively identify and address recurring issues.

