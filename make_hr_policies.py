"""Creates data/hr_policies.pdf. BrightTech and every rule in it are made up."""
import os
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak

PAGES = [
    ("1. Leave Policy", [
        ("1.1 Casual Leave", "Employees receive 12 days of casual leave per calendar year. Apply at least 2 days in advance. Unused casual leave does not carry forward."),
        ("1.2 Sick Leave", "Employees receive 10 days of sick leave per calendar year. A medical certificate is required for more than 2 days in a row. Inform your manager before 10 AM on the first day."),
        ("1.3 Earned Leave", "Employees receive 15 days of earned leave per calendar year. Apply at least 15 days in advance. Up to 30 days of earned leave can be carried forward."),
        ("1.4 Parental Leave", "Maternity leave is 26 weeks and paternity leave is 10 working days, both fully paid."),

        ("1.5 Bereavement Leave", "Employees receive 5 working days of paid leave after the death of a spouse, child, parent or sibling, and 2 days for a grandparent or parent-in-law. Inform your manager as soon as you can. Documents are not needed at the time of the request."),
        ("1.6 Marriage Leave", "Employees receive 5 working days of paid leave for their own marriage, once during their employment. Apply at least 30 days in advance."),
        ("1.7 Compensatory Off", "Employees asked to work on a weekend or public holiday receive one day off in return. The manager must approve the work beforehand. The day off must be taken within 60 days, or it lapses."),
        ("1.8 Unpaid Leave", "Unpaid leave may be requested only after paid leave is used up. It needs approval from both the manager and HR, and cannot exceed 30 days in a calendar year."),
        ("1.9 Public Holidays", "BrightTech gives 10 public holidays each year. HR publishes the list in December for the following year."),
    ]),
    ("2. Benefits", [
        ("2.1 Health Insurance", "The company provides health insurance of up to Rs 5,00,000 per year, covering the employee, spouse and two children."),
        ("2.2 Learning Allowance", "Each employee may claim up to Rs 20,000 per year for courses and certifications approved by their manager in advance."),
        ("2.3 Internet Allowance", "Employees approved for remote work receive Rs 1,000 per month towards internet costs."),

        ("2.4 Accident Insurance", "All employees are covered by personal accident insurance of Rs 10,00,000 from their first day. The company pays the full premium."),
        ("2.5 Wellness Allowance", "Employees may claim up to Rs 6,000 per year for gym, yoga or fitness class fees."),
        ("2.6 Referral Bonus", "An employee who refers a successful candidate receives Rs 25,000 after the new hire completes 6 months. Members of the HR team are not eligible."),
    ]),
    ("3. Reimbursement Policy", [
        ("3.1 How to Claim", "Submit claims on the finance portal within 30 days of spending, with the bill attached. Approved claims are paid with the next monthly salary."),
        ("3.2 Business Travel", "Economy class air fare and hotel stays of up to Rs 4,000 per night are reimbursed."),
        ("3.3 Meals During Travel", "Meals are reimbursed up to Rs 800 per day. Alcohol is not reimbursed."),

        ("3.4 Local Travel", "Taxi and auto fares for client visits are reimbursed at actual cost. Personal vehicle use is paid at Rs 10 per kilometre for cars and Rs 4 per kilometre for two-wheelers. Daily travel between home and office is not reimbursed."),
        ("3.5 Phone Bills", "Employees whose role requires client calls may claim up to Rs 700 per month."),
        ("3.6 Rejected Claims", "Claims without a bill, or submitted late, are rejected. An employee may ask the finance team to review a rejection within 7 days."),
    ]),
    ("4. Working Arrangements", [
        ("4.1 Working Hours", "The standard week is Monday to Friday, 9 hours a day including a 1 hour lunch break. Core hours, when everyone should be available, are 11 AM to 4 PM."),
        ("4.2 Remote Work", "Employees who have completed probation may work from home up to 2 days per week with manager approval. Remote days do not carry over to the next week."),
        ("4.3 Attendance", "Mark attendance on the HR portal each working day. Corrections must be requested within 3 working days."),
        ("4.4 Late Arrival", "Arriving after 11 AM without informing the manager more than 3 times in a month results in half a day being deducted from casual leave."),
    ]),
    ("5. Probation, Notice and Exit", [
        ("5.1 Probation", "New employees serve a probation period of 6 months. During probation they may take sick leave and casual leave, but not earned leave."),
        ("5.2 Notice Period", "The notice period is 30 days during probation and 60 days after confirmation."),
        ("5.3 Leave During Notice", "Earned leave cannot be taken during the notice period, except with written approval from HR."),
        ("5.4 Final Settlement", "Unused earned leave is paid out with the final settlement, which is processed within 45 days of the last working day. Company equipment must be returned first."),
    ]),
    ("6. Raising a Concern", [
        ("6.1 Grievances", "Raise workplace concerns with your manager or write to hr@brighttech.example. HR will acknowledge within 2 working days and aim to resolve the matter within 15 working days."),
        ("6.2 Harassment", "BrightTech does not tolerate harassment. Complaints go to the Internal Committee at ic@brighttech.example. They are handled confidentially, and retaliation against a complainant is prohibited."),
    ]),
]

def page_number(canvas, doc):
    canvas.drawCentredString(doc.pagesize[0] / 2, 30, f"Page {doc.page}")

styles = getSampleStyleSheet()
story = []
for i, (title, sections) in enumerate(PAGES):
    if i:
        story.append(PageBreak())
    story.append(Paragraph("BrightTech HR Policies", styles["Title"]))
    story.append(Paragraph(title, styles["Heading1"]))
    for heading, text in sections:
        story.append(Paragraph(heading, styles["Heading2"]))
        story.append(Paragraph(text, styles["BodyText"]))

os.makedirs("data", exist_ok=True)
SimpleDocTemplate("data/hr_policies.pdf").build(story, onFirstPage=page_number, onLaterPages=page_number)
print("Created data/hr_policies.pdf")
