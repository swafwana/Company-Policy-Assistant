"""Creates the handbook, IT guidelines and FAQ. All content is made up."""
import csv, os
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak

HANDBOOK = [
 ("1. About BrightTech", [
  ("1.1 What We Do", "BrightTech is a software company that builds business applications for small and medium companies."),
  ("1.2 Our Values", "We value honesty, customer focus, teamwork and continuous learning. Employees are expected to show these in daily work.")]),
 ("2. Code of Conduct", [
  ("2.1 Respect at Work", "Treat colleagues, clients and visitors with respect. Discrimination based on gender, religion, caste, age or disability is not allowed."),
  ("2.2 Conflict of Interest", "Declare to HR in writing any outside job, business or relationship that could affect your decisions. Working for a competitor is not allowed."),
  ("2.3 Gifts", "Employees may accept gifts from clients or vendors worth up to Rs 1,000. Anything of higher value must be declined or reported to HR. Cash is never accepted."),
  ("2.4 Confidentiality", "Do not share client data, source code or internal plans outside the company, during or after employment.")]),
 ("3. Workplace Practices", [
  ("3.1 Dress Code", "Dress is business casual from Monday to Thursday and casual on Friday. Wear formal clothes for client meetings."),
  ("3.2 ID Cards", "Wear your ID card inside the office. Report a lost card to the admin team within 24 hours."),
  ("3.3 Social Media", "Do not speak on behalf of BrightTech on social media unless the communications team has approved it.")]),
]

IT = [
 ("1. Passwords and Accounts", [
  ("1.1 Password Rules", "Passwords must be at least 12 characters long and include a letter, a number and a symbol. Change your password every 90 days."),
  ("1.2 Multi-Factor Authentication", "Multi-factor authentication is required for email, VPN and the source code repository."),
  ("1.3 Sharing", "Never share your password or one-time code, including with the IT team. The account locks after 5 failed attempts.")]),
 ("2. Devices and Network", [
  ("2.1 VPN", "Use the company VPN whenever you access internal systems from outside the office."),
  ("2.2 Company Laptops", "Lock your screen when you leave your desk. Only the IT team may approve new software installations."),
  ("2.3 Lost Devices", "Report a lost or stolen device to it@brighttech.example within 2 hours."),
  ("2.4 Public Wi-Fi", "Do not access client data over public Wi-Fi without the VPN.")]),
 ("3. Data and Security Incidents", [
  ("3.1 Data Classes", "Data is classed as Public, Internal or Confidential. Client data and salary details are Confidential."),
  ("3.2 Removable Drives", "USB drives are not allowed for Confidential data."),
  ("3.3 Phishing", "Do not open links or attachments from unknown senders. Forward suspicious emails to security@brighttech.example."),
  ("3.4 Incidents", "Report any suspected security incident to security@brighttech.example within 1 hour of noticing it.")]),
]

FAQ = [
 ("How many casual leaves do I get?", "12 days per calendar year. Unused casual leave does not carry forward."),
 ("How many sick leaves do I get?", "10 days per calendar year. A medical certificate is required for more than 2 days in a row."),
 ("How long do I have to submit an expense claim?", "30 days from spending, with the bill attached."),
 ("Can I work from home?", "After probation, up to 2 days per week with manager approval."),
 ("What is the notice period?", "30 days during probation and 60 days after confirmation."),
 ("How often do I change my password?", "Every 90 days."),
 ("What do I do if I lose my laptop?", "Report it to it@brighttech.example within 2 hours."),
 ("Who do I contact about harassment?", "Write to the Internal Committee at ic@brighttech.example."),
]

styles = getSampleStyleSheet()

def page_number(canvas, doc):
    canvas.drawCentredString(doc.pagesize[0] / 2, 30, f"Page {doc.page}")

def make_pdf(filename, doc_title, pages):
    story = []
    for i, (title, sections) in enumerate(pages):
        if i:
            story.append(PageBreak())
        story += [Paragraph(doc_title, styles["Title"]), Paragraph(title, styles["Heading1"])]
        for heading, text in sections:
            story += [Paragraph(heading, styles["Heading2"]), Paragraph(text, styles["BodyText"])]
    SimpleDocTemplate(f"data/{filename}").build(story, onFirstPage=page_number, onLaterPages=page_number)
    print("Created", filename)

os.makedirs("data", exist_ok=True)
make_pdf("employee_handbook.pdf", "BrightTech Employee Handbook", HANDBOOK)
make_pdf("it_security_guidelines.pdf", "BrightTech IT Security Guidelines", IT)
make_pdf("faq.pdf", "BrightTech FAQ", [("Common Questions", FAQ)])

with open("data/faq.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["question", "answer"])
    writer.writerows(FAQ)
print("Created faq.csv")