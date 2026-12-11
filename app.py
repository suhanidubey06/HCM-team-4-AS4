import streamlit as st
import pandas as pd
from io import BytesIO

# Meridian Web Services | MBA HCM e-Portfolio
# Figures are transcribed from the supplied Meridian presentation and Excel workbook.
# Financial outputs are recalculated transparently below; they are planning estimates.

st.set_page_config(
    page_title="Meridian Web Services | E-Portfolio",
    page_icon="☁️",
    layout="wide",
    initial_sidebar_state="expanded"
)

NAVY = "#10194B"
CYAN = "#19D5F2"
AMBER = "#F2B544"

st.markdown("""
<style>
    .stApp {background: #f5f7fc;}
    [data-testid="stSidebar"] {background: #10194B;}
    [data-testid="stSidebar"] * {color: white !important;}
    .hero {padding: 28px 30px; border-radius: 18px; color: white;
           background: linear-gradient(120deg,#10194B 0%,#202d75 65%,#087eaa 100%);}
    .hero h1 {font-size: 2.45rem; margin-bottom: 4px;}
    .hero p {font-size: 1.08rem; margin: 0; color: #dceaff;}
    .small-note {font-size: .85rem; color: #596579;}
    div[data-testid="stMetric"] {background: white; padding: 14px 16px;
       border-radius: 12px; border: 1px solid #e5eaf4;}
    h2, h3 {color: #17245c;}
</style>
""", unsafe_allow_html=True)

# ----------------------------- Source data -----------------------------
revenue = pd.DataFrame({
    "Revenue stream": [
        "AWS cloud platform subscriptions",
        "Managed network-security add-ons",
        "On-demand engineering services"
    ],
    "Units": [200, 50, 70],
    "Average annual value (₹ Cr)": [0.20, 0.50, 0.50],
    "Revenue (₹ Cr)": [40.0, 25.0, 35.0],
    "Revenue type": ["Recurring", "Recurring", "Project / retainer"]
})
functions = pd.DataFrame({
    "Function": ["Cloud Engineers", "Software Developers", "Operations & Customer Support",
                 "Sales & Business Development", "Marketing", "Finance", "HR & Administration"],
    "Employees": [55, 35, 30, 15, 7, 5, 6],
    "Average fixed salary (₹ lakh)": [21, 19.5, 12, 16, 13, 14, 11],
    "Example profiles": [
        "Cloud Infrastructure Engineer; DevOps Engineer; Cloud Security Engineer",
        "Backend Developer; Full-Stack Developer; Automation Developer",
        "Support Engineer; NOC Analyst; Customer Success Executive",
        "Account Executive; Solutions Consultant",
        "Digital Marketing Executive; Content Specialist",
        "Accountant; Billing Analyst",
        "Talent Acquisition Specialist; HR Executive; Admin Executive"
    ],
    "Role in model": ["Delivers cloud and security", "Delivers engineering", "Runs all service lines",
                      "Supports all revenue", "Supports lead generation", "Supports margin and cash",
                      "Supports people and compliance"]
})
functions["Fixed salary cost (₹ Cr)"] = (
    functions["Employees"] * functions["Average fixed salary (₹ lakh)"] / 100
)

# Workbook assumptions: ₹ crore unless stated otherwise.
fixed_salary = float(functions["Fixed salary cost (₹ Cr)"].sum())
benefits_rate = 0.18
hiring_rate = 0.05
benefits_cost = fixed_salary * benefits_rate
hiring_cost = fixed_salary * hiring_rate
manpower_cost = fixed_salary + benefits_cost + hiring_cost

cost_items = pd.DataFrame({
    "Cost category": [
        "AWS cloud operations, labs & platform environments",
        "Software development, platform & DevOps licences",
        "Network security & compliance tooling",
        "Network connectivity & cloud integration",
        "Engineering automation & platform improvement",
        "Sales commissions and pre-sales",
        "Marketing and brand building",
        "Customer workshops and travel",
        "Office, facilities and utilities",
        "Finance, legal, audit and insurance",
        "Recruitment tools and employee engagement",
        "Contingency reserve"
    ],
    "Annual cost (₹ Cr)": [2.4, 1.6, 1.4, 1.2, 2.0, 4.0, 2.2, 0.9, 1.8, 0.9, 0.5, 1.5],
    "Cost group": ["Cloud / technology"] * 5 + ["Sales & marketing"] * 3 + ["Administration"] * 4
})
cost_groups = cost_items.groupby("Cost group", as_index=False)["Annual cost (₹ Cr)"].sum()
cost_groups = pd.concat([
    cost_groups,
    pd.DataFrame([{"Cost group": "Manpower", "Annual cost (₹ Cr)": manpower_cost}])
], ignore_index=True)
operating_cost = float(cost_groups["Annual cost (₹ Cr)"].sum())
revenue_total = float(revenue["Revenue (₹ Cr)"].sum())
ebitda = revenue_total - operating_cost
depreciation = 3.0
ebit = ebitda - depreciation
interest = 1.0
pbt = ebit - interest
tax_rate = 0.25
tax = max(pbt, 0) * tax_rate
pat = pbt - tax

# ----------------------------- Sidebar -----------------------------
st.sidebar.title("MERIDIAN")
st.sidebar.caption("WEB SERVICES | HCM E-PORTFOLIO")
page = st.sidebar.radio("Navigate", [
    "Overview", "Business Model", "Revenue & Calculations",
    "People & Workforce", "HCM Framework", "Cloud Engineer Role",
    "Talent Acquisition", "Performance & Capability",
    "Engagement & Retention", "Mentor Feedback", "Sources & Notes"
])
st.sidebar.markdown("---")
st.sidebar.caption("MBA / HCM project portfolio")
st.sidebar.caption("Planning-stage proposal — not an operating business report")

# ----------------------------- Helpers -----------------------------
def money(value):
    return f"₹{value:,.2f} Cr"

def section_note(text):
    st.markdown(f'<p class="small-note">{text}</p>', unsafe_allow_html=True)

# ----------------------------- Pages -----------------------------
if page == "Overview":
    st.markdown("""
    <div class="hero">
      <h1>Meridian Web Services</h1>
      <p>Building a subscription-led cloud services business through people and technology.</p>
      <p style="margin-top:14px;font-size:.9rem;">A proposed managed-services business built around AWS-based cloud services.</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Annual revenue target", "₹100 Cr")
    c2.metric("Planned workforce", "153")
    c3.metric("Recurring revenue", "₹65 Cr", "65% of target")
    c4.metric("Manpower cost", money(manpower_cost))
    st.subheader("Project purpose")
    st.write(
        "This portfolio explains how Meridian could package AWS-based cloud services for SMEs "
        "and growing digital businesses, and how its people plan supports reliable delivery."
    )
    st.subheader("The three proposed service lines")
    a, b, c = st.columns(3)
    a.info("**AWS cloud platform subscription**\n\nManaged setup, monitoring, backup, support and usage visibility.")
    b.info("**Network-security add-on**\n\nAccess controls, firewall/WAF configuration, monitoring and incident support.")
    c.info("**On-demand engineering**\n\nCustom software, APIs, integrations, migration, DevOps and modernisation.")
    st.subheader("How the portfolio is organised")
    st.write("Business model → revenue calculations → workforce design → HCM interventions → mentor feedback and evidence.")
    section_note("Status: all figures describe an illustrative planning model. They are not actual revenue, employees, measured outcomes or approved vacancies.")

elif page == "Business Model":
    st.title("Business Model")
    st.markdown("### Mission")
    st.write("Simple, secure cloud for growing businesses.")
    st.markdown("### Vision")
    st.write("A trusted subscription-led cloud partner.")
    st.subheader("Target customers")
    st.write("Start-ups, SMEs, small and mid-sized businesses, and growing digital / service businesses.")
    st.subheader("Business Model Canvas")
    bmc = pd.DataFrame([
        ["Customer segments", "SMEs, start-ups and growing digital businesses needing cloud infrastructure and support."],
        ["Value proposition", "A simple subscription for AWS-based cloud services, managed operations and support, with optional security and engineering add-ons."],
        ["Channels", "Direct sales, digital marketing, referrals, SME networks, business associations and technical demonstrations."],
        ["Customer relationships", "Monthly/annual subscriptions, onboarding, service desk, agreed SLAs, usage reports, periodic reviews and renewals."],
        ["Revenue streams", "Cloud platform subscriptions; managed network-security add-ons; on-demand engineering projects / retainers."],
        ["Key resources", "Cloud Engineers, Software Developers, Operations & Support, proposed customer portal/service console and monitoring tools."],
        ["Key activities", "Package subscriptions, provision and monitor AWS environments, backup/support, manage security and deliver engineering projects."],
        ["Key partners", "AWS as proposed underlying provider; potential cybersecurity, connectivity, software and billing providers."],
        ["Cost structure", "People, cloud environments, software tools, security, connectivity, customer support, marketing, sales and administration."]
    ], columns=["BMC element", "Meridian proposal"])
    st.dataframe(bmc, use_container_width=True, hide_index=True)
    st.warning("AWS is the proposed underlying cloud provider. The supplied material does not establish an existing AWS reseller/partner relationship. Account ownership, partner permissions, commercial authority and customer billing must be confirmed.")

elif page == "Revenue & Calculations":
    st.title("Revenue Plan & Financial Calculations")
    st.write("Illustrative steady-state annual target. Change the unit counts or average contract values to explore scenarios.")
    st.subheader("Revenue assumptions")
    edited = revenue.copy()
    edited["Units"] = [
        st.number_input("Annual cloud subscriptions", min_value=0, value=200, step=10),
        st.number_input("Annual security contracts", min_value=0, value=50, step=5),
        st.number_input("Engineering projects / retainers", min_value=0, value=70, step=5)
    ]
    edited["Average annual value (₹ Cr)"] = [
        st.number_input("Average cloud subscription value (₹ Cr)", min_value=0.0, value=0.20, step=0.01, format="%.2f"),
        st.number_input("Average security contract value (₹ Cr)", min_value=0.0, value=0.50, step=0.01, format="%.2f"),
        st.number_input("Average engineering project value (₹ Cr)", min_value=0.0, value=0.50, step=0.01, format="%.2f")
    ]
    edited["Revenue (₹ Cr)"] = edited["Units"] * edited["Average annual value (₹ Cr)"]
    total = float(edited["Revenue (₹ Cr)"].sum())
    edited["Share (%)"] = (edited["Revenue (₹ Cr)"] / total * 100) if total else 0
    st.dataframe(edited, use_container_width=True, hide_index=True)
    k1, k2, k3 = st.columns(3)
    k1.metric("Scenario revenue", money(total))
    recurring = float(edited.loc[:1, "Revenue (₹ Cr)"].sum())
    k2.metric("Recurring component", money(recurring))
    k3.metric("Project-based component", money(float(edited.loc[2, "Revenue (₹ Cr)"])))
    st.subheader("Revenue mix")
    st.caption("Annual revenue by service line (₹ crore)")
    revenue_chart = edited.set_index("Revenue stream")[["Revenue (₹ Cr)"]]
    st.bar_chart(revenue_chart, use_container_width=True)
    st.markdown("**Calculation method**")
    for _, r in edited.iterrows():
        st.write(f"{int(r['Units']):,} × ₹{r['Average annual value (₹ Cr)']:.2f} Cr = **{money(r['Revenue (₹ Cr)'])}** — {r['Revenue stream']}")
    st.write(f"**Total = {money(total)}**")
    section_note("The source workbook's base case is 200 × ₹0.20 Cr = ₹40 Cr; 50 × ₹0.50 Cr = ₹25 Cr; and 70 × ₹0.50 Cr = ₹35 Cr. The contract counts and values are assumptions, not confirmed sales.")

    st.divider()
    st.subheader("Base-case operating cost and profit build-up")
    st.write("This view recalculates the workbook's base case using its stated salary and operating-cost assumptions.")
    p1, p2, p3, p4 = st.columns(4)
    p1.metric("Manpower", money(manpower_cost))
    p2.metric("Other operating cost", money(operating_cost - manpower_cost))
    p3.metric("EBITDA", money(ebitda))
    p4.metric("Profit after tax", money(pat))
    pnl = pd.DataFrame({
        "P&L line": ["Revenue", "Operating expenses", "EBITDA", "Depreciation", "EBIT", "Interest", "Profit before tax", "Tax provision", "Profit after tax"],
        "₹ Cr": [revenue_total, operating_cost, ebitda, depreciation, ebit, interest, pbt, tax, pat]
    })
    st.dataframe(pnl, use_container_width=True, hide_index=True)
    st.caption("Illustrative P&L values (₹ crore)")
    pnl_chart = pnl.set_index("P&L line")[["₹ Cr"]]
    st.bar_chart(pnl_chart, use_container_width=True)
    section_note("P&L formulas: EBITDA = revenue − operating expenses; EBIT = EBITDA − depreciation; PBT = EBIT − interest; tax = 25% of positive PBT; PAT = PBT − tax. Depreciation ₹3 Cr, interest ₹1 Cr and tax rate 25% are workbook assumptions. Customer AWS usage is excluded unless re-billed; if re-billed, AWS cost of sales and gross-versus-net treatment must be reviewed.")

elif page == "People & Workforce":
    st.title("People & Workforce Plan")
    st.metric("Total planned workforce", "153 employees")
    st.write("Seven-function structure from the supplied Manpower Plan. These are planned positions, not existing employees or approved vacancies.")
    st.dataframe(functions, use_container_width=True, hide_index=True)
    st.caption("Planned headcount by function")
    workforce_chart = functions.set_index("Function")[["Employees"]]
    st.bar_chart(workforce_chart, horizontal=True, use_container_width=True)
    st.subheader("Manpower cost calculation")
    st.write(f"Fixed salary budget = **{money(fixed_salary)}**")
    st.write(f"Benefits & statutory allowance = {benefits_rate:.0%} × {money(fixed_salary)} = **{money(benefits_cost)}**")
    st.write(f"Hiring, onboarding & training reserve = {hiring_rate:.0%} × {money(fixed_salary)} = **{money(hiring_cost)}**")
    st.write(f"Total manpower cost = {money(fixed_salary)} + {money(benefits_cost)} + {money(hiring_cost)} = **{money(manpower_cost)}**")
    st.metric("Total manpower cost", money(manpower_cost))
    section_note("Average annual fixed salaries are planning assumptions from the workbook, not verified market salary quotes. The benefits allowance is 18% and hiring/onboarding/training reserve is 5% of fixed salary.")
    st.subheader("Tesco benchmark cross-check")
    revenue_per_colleague = 2613.1 / 4000
    workforce_equivalent = 100 / revenue_per_colleague
    st.write(f"Tesco FY2025 revenue per colleague = ₹2,613.1 Cr ÷ 4,000 = **₹{revenue_per_colleague:.4f} Cr** (about ₹{revenue_per_colleague*100:.2f} lakh).")
    st.write(f"Meridian benchmark workforce equivalent = ₹100 Cr ÷ ₹{revenue_per_colleague:.4f} Cr = **{workforce_equivalent:.1f}, approximately 153 people**.")
    st.warning("Tesco is a reference benchmark only. Tesco cost ratios are not used to calculate Meridian's bottom-up manpower budget.")

elif page == "HCM Framework":
    st.title("From Business Requirements to HCM")
    stages = ["Business requirements", "Workforce planning", "Talent acquisition", "Onboarding",
              "Performance management", "Learning & development", "Engagement & retention"]
    st.markdown(" → ".join([f"**{s}**" for s in stages]))
    st.subheader("Three priority HCM functions")
    st.markdown("#### 1. Talent Acquisition")
    st.write("Source and assess cloud talent against role requirements; build a talent pool and verify skills, availability and consent.")
    st.markdown("#### 2. Performance & Capability Development")
    st.write("Set expectations, monitor performance, identify skill gaps, train, evaluate and repeat the review cycle.")
    st.markdown("#### 3. Engagement & Retention")
    st.write("Address on-call fatigue and burnout through fair rotations, wellbeing support, recognition, mentoring, career development and employee feedback.")
    st.subheader("Why HCM matters to Meridian")
    st.write("- Reliable service delivery protects the planned ₹65 Cr recurring revenue stream.")
    st.write("- A 153-person proposed workforce needs structured hiring, onboarding and development.")
    st.write("- Cloud skills are important to service continuity; retention helps protect customer and technical knowledge.")
    section_note("The three focus areas are the team's proposed HCM priorities, not evidence of completed HR interventions.")

elif page == "Cloud Engineer Role":
    st.title("Focus Role: Cloud Engineer")
    c1, c2 = st.columns(2)
    c1.metric("Planned Cloud Engineers", "55")
    c2.metric("Role purpose", "Secure • Available • Cost-efficient")
    st.subheader("Role purpose")
    st.write("Keep customer AWS environments secure, available and cost-efficient.")
    st.subheader("Key responsibilities")
    st.write("- Manage cloud infrastructure and configurations\n- Monitor service availability\n- Handle incidents and escalation\n- Manage backups and security controls\n- Optimise cloud costs")
    st.subheader("Technical skills in the project brief")
    st.write("EC2 · S3 · VPC · IAM · RDS · EKS · CloudWatch · Terraform")
    st.subheader("KSAB profile")
    ksab = pd.DataFrame([
        ["Knowledge", "Cloud, networking and security concepts"],
        ["Skills", "Configure, monitor and troubleshoot cloud environments"],
        ["Aptitude", "Prioritise incidents and work through problems"],
        ["Behaviour", "Ownership, teamwork and responsible communication"]
    ], columns=["KSAB", "Expected profile"])
    st.dataframe(ksab, use_container_width=True, hide_index=True)
    st.subheader("Performance measures to be agreed")
    st.write("Uptime, incident response and cost savings are relevant performance areas. Numeric targets must be agreed with engineering leadership.")
    st.warning("Years of experience, certifications, numeric KPI targets and competitor vacancy benchmarks were not confirmed in the supplied files. Add verified evidence before presenting them as facts.")

elif page == "Talent Acquisition":
    st.title("Talent Acquisition — Sourcing")
    st.write("Proposed sourcing flow: Talent Acquisition → Sourcing → LinkedIn search → Profile matching → Talent pool.")
    st.subheader("Search and screening evidence")
    st.write("The presentation identifies one public profile as a potential sourcing lead only. It is not a confirmed applicant or selected employee.")
    st.markdown("[Open the public profile referenced in the presentation](https://in.linkedin.com/in/abhishek-mohire-cloud)")
    st.subheader("Skills comparison — status in source presentation")
    screening = pd.DataFrame({
        "Meridian job requirement": ["AWS infrastructure", "EC2 · S3 · VPC", "IAM", "RDS · EKS",
                                     "CloudWatch / monitoring", "Terraform", "Incident management", "Backup & DR"],
        "Public profile status in deck": ["Stated", "Stated", "Stated", "Stated", "Stated", "Stated", "Stated", "Stated"],
        "Verification": ["Pending"] * 8
    })
    st.dataframe(screening, use_container_width=True, hide_index=True)
    st.subheader("Team evidence checklist")
    st.write("- Attach actual search strings and search criteria.\n- Attach candidate identification evidence.\n- Complete a skills comparison using verified information.\n- Maintain an anonymised sourcing tracker.\n- Save sourcing evidence and record verification status.")
    st.warning("The supplied presentation explicitly says the profile was not opened or verified by the deck builder. Availability, qualifications and consent must be checked. Do not treat the profile as a candidate of record.")

elif page == "Performance & Capability":
    st.title("Performance & Capability Development")
    st.markdown("**Review cycle:** Set expectations → Monitor → Identify skill gaps → Train → Evaluate → Repeat.")
    st.subheader("Illustrative training intervention")
    st.write("**Role:** Cloud Engineer")
    st.write("**Skill gap example:** Slow triage of CloudWatch alerts.")
    st.write("**Training:** CloudWatch alarms and incident runbook workshop.")
    st.write("**Practice:** Simulated incident drill.")
    st.write("**Evaluation:** Response time and post-incident review.")
    st.subheader("Suggested evidence to add after the activity")
    st.write("- Training agenda and learning objectives\n- Attendance / participation record\n- Before-and-after assessment results\n- Incident simulation observations\n- Manager feedback and agreed next steps")
    st.warning("This is an illustrative intervention from the presentation, not a completed training activity. Uptime and response-time targets are to be agreed with engineering leadership; no numeric targets are invented.")

elif page == "Engagement & Retention":
    st.title("Engagement & Retention")
    st.subheader("Problem → Intervention → Expected outcome")
    left, mid, right = st.columns(3)
    left.error("**Risks**\n\nOn-call fatigue\n\nBurnout\n\nAttrition\n\nKnowledge loss")
    mid.info("**Interventions**\n\nFair on-call rota\n\nWellbeing support\n\nRecognition\n\nCareer development\n\nMentoring\n\nEmployee feedback")
    right.success("**Intended outcomes**\n\nCommitment\n\nRetention\n\nStable service")
    st.subheader("How to evaluate the intervention")
    st.write("Collect baseline and follow-up evidence such as employee feedback, rota fairness reviews, absence/attrition trends and service continuity indicators. Define measures and time periods with the responsible team before reporting results.")
    st.warning("The presentation describes intended outcomes only. It does not provide measured retention, engagement or service results.")

elif page == "Mentor Feedback":
    st.title("Mentor Feedback & Project Reflection")
    st.write("Complete this section after the actual mentor meeting. Do not enter assumed feedback.")
    with st.form("mentor_form"):
        mentor = st.text_input("Mentor name and role")
        meeting_date = st.date_input("Meeting date")
        reason = st.text_area("Reason for selecting this mentor")
        topics = st.text_area("Discussion topics")
        advice = st.text_area("Advice received — use the mentor's actual words where possible")
        impact = st.text_area("Impact on the Meridian project")
        exact_feedback = st.text_area("Exact feedback received")
        changes = st.text_area("Changes made after feedback")
        evidence = st.text_input("Evidence link (meeting notes / approved proof)")
        submitted = st.form_submit_button("Preview mentor record")
    if submitted:
        record = pd.DataFrame([{
            "Mentor": mentor, "Role": "", "Meeting date": str(meeting_date),
            "Reason": reason, "Topics": topics, "Advice": advice, "Impact": impact,
            "Exact feedback": exact_feedback, "Changes made": changes, "Evidence": evidence
        }])
        st.success("Draft record preview — verify accuracy before publishing.")
        st.dataframe(record, use_container_width=True, hide_index=True)
        st.download_button("Download mentor record (CSV)", record.to_csv(index=False).encode("utf-8"),
                           file_name="meridian_mentor_feedback.csv", mime="text/csv")
    section_note("The supplied presentation contains placeholders for mentor name, role, date, reason, advice, impact, exact feedback and changes. Complete them only with real meeting evidence.")

elif page == "Sources & Notes":
    st.title("Sources, Methodology & Limitations")
    st.subheader("Files used")
    st.write("1. Meridian_HCM_Presentation_v2.pptx — 11-slide project presentation.")
    st.write("2. Meridian_AWS_Cloud_Subscription_Model_Tesco_Benchmark_Aligned.xlsx — business model, revenue plan, manpower plan, detailed cost sheet, projected P&L, assumptions and risks.")
    st.subheader("Key source distinctions")
    st.write("- Meridian is a proposed planning-stage business, not an established operating company.")
    st.write("- ₹100 Cr is an illustrative steady-state annual revenue target, not guaranteed revenue.")
    st.write("- The 153 employees are planned positions, not current employees or approved vacancies.")
    st.write("- Salary and operating-cost values are planning assumptions, not verified market quotes or vendor quotations.")
    st.write("- Tesco is a benchmark reference only; its cost ratios are separate from Meridian's bottom-up cost model.")
    st.write("- AWS is the proposed underlying cloud provider; partner/reseller permissions and billing arrangements require confirmation.")
    st.write("- HCM outcomes are intended outcomes unless actual evidence is added.")
    st.subheader("Base-case calculation summary")
    summary = pd.DataFrame([
        ["Revenue", revenue_total, "₹40 Cr + ₹25 Cr + ₹35 Cr"],
        ["Fixed salary", fixed_salary, "Sum of employees × average fixed salary, converted from lakh to crore"],
        ["Benefits", benefits_cost, "18% × fixed salary"],
        ["Hiring / onboarding / training", hiring_cost, "5% × fixed salary"],
        ["Total manpower", manpower_cost, "Fixed salary + benefits + hiring reserve"],
        ["Total operating expenses", operating_cost, "Manpower + technology + sales/marketing + administration"],
        ["EBITDA", ebitda, "Revenue − operating expenses"],
        ["Profit after tax", pat, "PBT − assumed 25% tax provision"]
    ], columns=["Measure", "₹ Cr", "Formula / basis"])
    st.dataframe(summary, use_container_width=True, hide_index=True)
    st.subheader("Before publishing to GitHub")
    st.write("- Replace all mentor placeholders with actual verified information.\n- Add real sourcing and training evidence if completed.\n- Confirm AWS commercial authority and customer billing treatment.\n- Check all salary and cost assumptions with the project team.\n- Do not publish personal candidate contact details or confidential information.")

st.markdown("---")
st.caption("Meridian Web Services | MBA HCM E-Portfolio | Built from the supplied project presentation and financial workbook.")
