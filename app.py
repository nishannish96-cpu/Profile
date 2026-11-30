from flask import Flask, render_template_string

app = Flask(__name__, static_folder=".", static_url_path="/static")

# Portfolio & Resume Data
PROFILE_DATA = {
    "name": "Mohammed Nishan",
    "brand_text": "NISHAN",
    "location_upper": "AL KHOBAR, SAUDI ARABIA",
    "origin": "Mangalore, Karnataka, India",
    "eyebrow": "THE SPECIALIST",
    "headline_top": "SECURITY MEETS",
    "headline_bottom": "INFRASTRUCTURE.",
    # Hero portrait in repo root (profile.png)
    "photo_url": "/static/profile.png",
    # Dedicated passport photo in repo root (pass.jpg)
    "passport_photo_url": "/static/pass.jpg",
    "meta": {
        "availability": "Immediate / Transferable",
        "mobility": "Al Khobar, KSA • Mangalore, India • Willing to Relocate",
        "languages": "English, Hindi, Kannada"
    },
    "contact": {
        "email": "nishannish96@gmail.com",
        "phone_sa": "+966 54 989 6686",
        "whatsapp_sa": "966549896686",
        "phone_in": "+91 85488 45597",
        "whatsapp_in": "918548845597",
        "linkedin": "https://www.linkedin.com/in/your-profile"
    },
    "bio_p1": (
        "I design, install, and commission enterprise IP CCTV architectures, biometric access control, "
        "speed gates, and structured TCP/IP network infrastructure, backed by certified Health, Safety & "
        "Environment (HSE) leadership."
    ),
    "bio_p2": (
        "Originally from Mangalore, Karnataka, I'm based in Al Khobar, Saudi Arabia, where my work "
        "spans large-scale surveillance deployments, VMS/SIMS operations, and industrial site safety."
    ),
    "it_summary": (
        "Results-driven Network and Surveillance Technician with 4+ years of hands-on experience designing, "
        "installing, and commissioning enterprise IP CCTV systems, VMS/SIMS platforms, biometric access control, "
        "speed gates, and structured TCP/IP network infrastructure across commercial and retail environments."
    ),
    "hse_summary": (
        "NEBOSH-certified Health, Safety & Environment (HSE) Officer and Engineer with 3+ years of field "
        "experience in hazard identification, risk assessments, scaffolding and fall protection compliance, "
        "incident investigation, and toolbox talks across large-scale construction projects."
    ),
    "experience": [
        {
            "role": "Network and Surveillance Technician",
            "company": "Vision Angle Security Est",
            "location": "Al Khobar, Saudi Arabia",
            "period": "April 2023 – Present",
            "track": "it",
            "highlights": [
                "Design, install, and commission IP camera networks, PTZ systems, NVRs/DVRs, and speed gates across Hikvision, CP Plus, and Dahua hardware.",
                "Configure managed switches (Cisco, Hikvision, TP-Link), VLANs, firewall rules, and Cat6/Fiber infrastructure.",
                "Manage Video Management Software (VMS), video analytics, motion detection, and Security Information Management Systems (SIMS)."
            ]
        },
        {
            "role": "Safety Officer",
            "company": "Infiniti Building Solution Pvt Ltd",
            "location": "India",
            "period": "September 2021 – March 2022",
            "track": "hse",
            "highlights": [
                "Conducted site hazard identifications, risk assessments, and daily toolbox talks.",
                "Supervised safe handling, storage, and disposal of hazardous materials and maintained statutory HSE compliance records."
            ]
        },
        {
            "role": "Safety Engineer",
            "company": "Westline Builders Pvt Ltd",
            "location": "India",
            "period": "September 2019 – February 2021",
            "track": "hse",
            "highlights": [
                "Monitored high-rise construction safety, scaffolding integrity, and fall protection compliance.",
                "Led incident investigations, prepared risk assessments, and enforced site-wide safety protocols across engineering teams."
            ]
        }
    ],
    "projects": [
        {
            "title": "Integrated Access Control, Speed Gates & Voice Alarm Systems",
            "tag": "Physical Security • Al Khobar, KSA",
            "track": "it",
            "description": (
                "Commissioned pedestrian speed gates, Hikvision FCT biometric terminals, magnetic locks, gate intercoms, "
                "Spottune Stream commercial audio, and HI-POWER LPA-119 voice alarm panels integrated with VMS/SIMS."
            )
        },
        {
            "title": "High-Rise Construction HSE Compliance & Risk Auditing",
            "tag": "HSE Engineering • NEBOSH IG1",
            "track": "hse",
            "description": (
                "Executed comprehensive site hazard assessments, scaffold and fall-protection inspections, hazardous "
                "material disposal audits, and incident investigations across multi-contractor construction sites."
            )
        }
    ],
    "education": [
        {
            "degree": "Diploma in Fire and Safety",
            "institution": "Fire & Safety Engineering Institute",
            "details": "Specialized in industrial safety, fire prevention, and hazard management."
        },
        {
            "degree": "Pre-University Commerce (CEBA)",
            "institution": "St. Aloysius PU College, Mangalore",
            "details": "Computer Science, Economics, Business Studies, and Accountancy."
        }
    ],
    "certifications": [
        "NEBOSH International General Certificate (IG1)",
        "Risk Assessment & Hazard Identification",
        "Internal Auditor Training",
        "Fall Protection & Scaffold Safety",
        "Confined Space Safety",
        "Offshore Oil and Gas Introduction",
        "Behavior-Based Safety (BBS)",
        "Food and Hygiene Safety",
        "Accident Investigation & Environmental Awareness"
    ],
    "skills": {
        "Surveillance & Security": ["IP CCTV (Hikvision / Dahua / CP Plus)", "Analog-to-IP Migration", "VMS / SIMS", "Speed Gates & FCT Biometrics", "Voice Alarm & Stream Audio"],
        "Networking & IT": ["TCP/IP & VLANs", "Cisco / TP-Link Managed Switches", "Firewall & SADP / PuTTY", "Cat6 / Fiber Termination", "Python / FastAPI / Flask"],
        "HSE Management": ["Risk Assessment", "NEBOSH IG1 Standards", "Safety Auditing", "Scaffold & Fall Protection", "Toolbox Talks", "Incident Investigation"]
    }
}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ data.name }} | Portfolio</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-primary: #06080b;
            --bg-surface: #0c1016;
            --border-subtle: #1e2530;
            --text-primary: #f1f5f9;
            --text-secondary: #9ca3af;
            --accent-blue: #38bdf8;
            --accent-blue-hover: #7dd3fc;
            --gold-accent: #d4af37;
            --logo-color: #f6e3a1;
        }
        body.light-theme {
            --bg-primary: #f4f6f9;
            --bg-surface: #ffffff;
            --border-subtle: #cbd5e1;
            --text-primary: #0f172a;
            --text-secondary: #475569;
            --accent-blue: #0284c7;
            --accent-blue-hover: #0369a1;
            --logo-color: #9a6b09;
        }
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        html {
            scroll-behavior: smooth;
        }
        body {
            background-color: var(--bg-primary);
            color: var(--text-primary);
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            line-height: 1.65;
            transition: background-color 0.25s ease, color 0.25s ease;
            -webkit-font-smoothing: antialiased;
        }

        /* Full-width Top Navbar */
        header.site-header {
            border-bottom: 1px solid var(--border-subtle);
            position: sticky;
            top: 0;
            z-index: 50;
            background-color: rgba(6, 8, 11, 0.92);
            backdrop-filter: blur(10px);
            transition: background-color 0.25s ease, border-color 0.25s ease;
        }
        body.light-theme header.site-header {
            background-color: rgba(244, 246, 249, 0.92);
        }
        .nav-inner {
            max-width: 1240px;
            margin: 0 auto;
            padding: 1rem 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .brand-lockup {
            display: inline-flex;
            align-items: center;
            gap: 0.7rem;
            text-decoration: none;
        }
        .brand-monogram {
            height: 36px;
            width: auto;
            color: var(--logo-color);
            transition: color 0.25s ease;
        }
        .brand-wordmark {
            font-family: 'Archivo Black', 'Inter', sans-serif;
            font-size: 1rem;
            letter-spacing: 0.14em;
            color: var(--text-primary);
            text-transform: uppercase;
        }
        .brand-wordmark span {
            color: var(--accent-blue);
        }
        .nav-right {
            display: flex;
            align-items: center;
            gap: 2rem;
        }
        .nav-links {
            display: flex;
            align-items: center;
            gap: 1.75rem;
        }
        .nav-links a {
            color: var(--text-secondary);
            text-decoration: none;
            font-size: 0.875rem;
            font-weight: 500;
            transition: color 0.2s;
        }
        .nav-links a:hover,
        .nav-links a.active {
            color: var(--accent-blue);
        }
        .btn-contact-nav {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.55rem 1.1rem;
            border: 1px solid var(--border-subtle);
            border-radius: 6px;
            color: var(--text-primary);
            text-decoration: none;
            font-size: 0.85rem;
            font-weight: 500;
            transition: border-color 0.2s, color 0.2s;
        }
        .btn-contact-nav:hover {
            border-color: var(--accent-blue);
            color: var(--accent-blue);
        }
        .theme-toggle {
            width: 38px;
            height: 38px;
            border-radius: 50%;
            border: 1px solid var(--border-subtle);
            background: transparent;
            color: var(--text-secondary);
            display: inline-flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            transition: border-color 0.2s, color 0.2s;
        }
        .theme-toggle:hover {
            border-color: var(--accent-blue);
            color: var(--accent-blue);
        }

        /* Main Container */
        .wrapper {
            max-width: 1240px;
            margin: 0 auto;
            padding: 0 2rem;
        }

        /* Split Hero Section */
        .hero-split {
            display: grid;
            grid-template-columns: 0.82fr 1.18fr;
            gap: 4rem;
            align-items: start;
            padding-top: 2rem;
            padding-bottom: 4.5rem;
            border-bottom: 1px solid var(--border-subtle);
        }
        .hero-left-col {
            display: flex;
            flex-direction: column;
            background: transparent;
        }
        .profile-photo-img {
            width: 100%;
            max-width: 400px;
            margin: 0 auto;
            height: auto;
            max-height: 550px;
            object-fit: cover;
            object-position: top center;
            display: block;
            background: transparent;
            border: none;
            box-shadow: none;
            border-radius: 0;
        }
        .identity-block {
            border-top: 1px solid var(--border-subtle);
            padding-top: 1.35rem;
        }
        .identity-block h2 {
            font-family: 'Inter', sans-serif;
            font-size: clamp(1.85rem, 3vw, 2.35rem);
            font-weight: 700;
            color: var(--text-primary);
            letter-spacing: -0.02em;
            line-height: 1.15;
            margin-bottom: 0.45rem;
        }
        .identity-block .location-upper {
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.22em;
            text-transform: uppercase;
            color: var(--text-secondary);
        }

        /* Right Column */
        .hero-right-col {
            padding-top: 0.5rem;
        }
        .eyebrow {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            color: var(--accent-blue);
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.18em;
            text-transform: uppercase;
            margin-bottom: 1.1rem;
        }
        .eyebrow::before {
            content: "";
            display: inline-block;
            width: 24px;
            height: 2px;
            background-color: var(--accent-blue);
        }
        .hero-headline {
            font-family: 'Archivo Black', 'Inter', sans-serif;
            font-size: clamp(2.4rem, 4.6vw, 4rem);
            line-height: 1.03;
            letter-spacing: -0.02em;
            text-transform: uppercase;
            margin-bottom: 1.75rem;
        }
        .hero-headline .line-white {
            display: block;
            color: var(--text-primary);
        }
        .hero-headline .line-blue {
            display: block;
            color: var(--accent-blue);
        }
        .hero-bio {
            color: var(--text-secondary);
            font-size: 0.98rem;
            max-width: 580px;
            margin-bottom: 1.1rem;
        }
        .hero-actions {
            display: flex;
            flex-wrap: wrap;
            gap: 0.85rem;
            margin-top: 1.85rem;
            margin-bottom: 2rem;
        }
        .btn-primary {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            background-color: var(--accent-blue);
            color: #041019;
            font-weight: 600;
            font-size: 0.88rem;
            padding: 0.78rem 1.3rem;
            border-radius: 6px;
            text-decoration: none;
            transition: background-color 0.2s, transform 0.15s;
        }
        .btn-primary:hover {
            background-color: var(--accent-blue-hover);
            transform: translateY(-1px);
        }
        .btn-outline {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            background-color: transparent;
            color: var(--text-primary);
            font-weight: 500;
            font-size: 0.88rem;
            padding: 0.78rem 1.3rem;
            border-radius: 6px;
            border: 1px solid var(--border-subtle);
            text-decoration: none;
            transition: border-color 0.2s, color 0.2s;
        }
        .btn-outline:hover {
            border-color: var(--accent-blue);
            color: var(--accent-blue);
        }

        /* Education & Certifications Accordion */
        details.edu-accordion {
            border-top: 1px solid var(--border-subtle);
            padding-top: 1.1rem;
            margin-bottom: 1.5rem;
            max-width: 620px;
        }
        details.edu-accordion summary {
            list-style: none;
            cursor: pointer;
            font-size: 0.92rem;
            font-weight: 600;
            color: var(--text-primary);
            display: flex;
            align-items: center;
            gap: 0.6rem;
            user-select: none;
        }
        details.edu-accordion summary::-webkit-details-marker {
            display: none;
        }
        details.edu-accordion summary .arrow {
            font-size: 0.68rem;
            transition: transform 0.2s ease;
        }
        details.edu-accordion[open] summary .arrow {
            transform: rotate(90deg);
            color: var(--accent-blue);
        }
        .accordion-body {
            padding-top: 1.1rem;
            display: grid;
            gap: 0.9rem;
        }
        .edu-item {
            background: var(--bg-surface);
            border: 1px solid var(--border-subtle);
            border-radius: 8px;
            padding: 1rem 1.15rem;
        }
        .edu-item h4 {
            font-size: 0.95rem;
            color: var(--text-primary);
            margin-bottom: 0.2rem;
        }
        .edu-item .inst {
            font-size: 0.85rem;
            color: var(--accent-blue);
            margin-bottom: 0.3rem;
        }
        .edu-item p {
            font-size: 0.85rem;
            color: var(--text-secondary);
        }
        .cert-pills {
            display: flex;
            flex-wrap: wrap;
            gap: 0.45rem;
            margin-top: 0.45rem;
        }
        .cert-pill {
            font-size: 0.78rem;
            color: var(--text-primary);
            background: rgba(56, 189, 248, 0.08);
            border: 1px solid rgba(56, 189, 248, 0.25);
            padding: 0.25rem 0.65rem;
            border-radius: 4px;
        }

        /* "Watch portfolio reel" Banner Card + Architecture Gallery */
        details.reel-card {
            max-width: 620px;
            border: 1px solid #1e293b;
            border-radius: 10px;
            overflow: hidden;
            background:
                linear-gradient(90deg, rgba(8, 13, 22, 0.94) 0%, rgba(12, 24, 42, 0.82) 55%, rgba(14, 34, 62, 0.72) 100%),
                repeating-linear-gradient(90deg, rgba(56, 189, 248, 0.06) 0px, rgba(56, 189, 248, 0.06) 1px, transparent 1px, transparent 18px);
        }
        details.reel-card summary {
            list-style: none;
            cursor: pointer;
            padding: 1.15rem 1.35rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            user-select: none;
        }
        details.reel-card summary::-webkit-details-marker {
            display: none;
        }
        .reel-left {
            display: flex;
            align-items: center;
            gap: 1rem;
        }
        .play-circle {
            width: 42px;
            height: 42px;
            border-radius: 50%;
            border: 1.5px solid var(--accent-blue);
            background: rgba(56, 189, 248, 0.12);
            color: var(--accent-blue);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.85rem;
            flex-shrink: 0;
        }
        .reel-title {
            font-size: 1.12rem;
            font-weight: 700;
            color: #ffffff;
        }
        .reel-sub {
            font-size: 0.78rem;
            color: #94a3b8;
        }
        .reel-chevron {
            color: #94a3b8;
            font-size: 0.9rem;
            transition: transform 0.2s ease;
        }
        details.reel-card[open] .reel-chevron {
            transform: rotate(180deg);
            color: var(--accent-blue);
        }
        .reel-body {
            padding: 1.1rem 1.35rem 1.35rem 1.35rem;
            border-top: 1px solid rgba(56, 189, 248, 0.18);
            color: #cbd5e1;
            font-size: 0.88rem;
            display: grid;
            gap: 1rem;
        }
        .gallery-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
            gap: 0.75rem;
        }
        .gallery-thumb {
            background: #070b12;
            border: 1px solid #1e293b;
            border-radius: 8px;
            padding: 0.65rem;
            text-align: left;
            cursor: pointer;
            color: #f1f5f9;
            font-family: inherit;
            transition: border-color 0.2s, transform 0.15s;
            display: flex;
            flex-direction: column;
            gap: 0.45rem;
        }
        .gallery-thumb:hover {
            border-color: var(--accent-blue);
            transform: translateY(-2px);
        }
        .gallery-thumb svg {
            width: 100%;
            height: 82px;
            border-radius: 5px;
            background: #0a101a;
            border: 1px solid #172033;
        }
        .gallery-thumb-title {
            font-size: 0.78rem;
            font-weight: 700;
            color: #f8fafc;
            line-height: 1.3;
        }
        .gallery-thumb-meta {
            font-size: 0.7rem;
            color: #38bdf8;
        }

        /* Architecture Lightbox Modal */
        .arch-modal {
            position: fixed;
            inset: 0;
            z-index: 100;
            background: rgba(3, 6, 12, 0.88);
            backdrop-filter: blur(8px);
            display: none;
            align-items: center;
            justify-content: center;
            padding: 1.25rem;
        }
        .arch-modal.open {
            display: flex;
        }
        .arch-modal-card {
            width: 100%;
            max-width: 820px;
            background: #0c121c;
            border: 1px solid #263348;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 25px 60px rgba(0, 0, 0, 0.65);
            color: #f1f5f9;
        }
        .arch-modal-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 1rem;
            padding: 1rem 1.35rem;
            border-bottom: 1px solid #1e293b;
        }
        .arch-modal-badge {
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            color: #38bdf8;
        }
        .arch-modal-close {
            background: #172033;
            border: 1px solid #2c3b54;
            color: #f8fafc;
            width: 34px;
            height: 34px;
            border-radius: 6px;
            font-size: 1.1rem;
            cursor: pointer;
        }
        .arch-modal-close:hover {
            border-color: #38bdf8;
            color: #38bdf8;
        }
        .arch-modal-canvas {
            padding: 1.25rem;
            background: #070b12;
            border-bottom: 1px solid #1e293b;
        }
        .arch-modal-canvas svg {
            width: 100%;
            height: auto;
            max-height: 340px;
            display: block;
        }
        .arch-modal-footer {
            padding: 1.15rem 1.35rem;
            display: flex;
            justify-content: space-between;
            align-items: flex-end;
            flex-wrap: wrap;
            gap: 1rem;
        }
        .arch-modal-info h3 {
            font-size: 1.1rem;
            margin-bottom: 0.3rem;
            color: #ffffff;
        }
        .arch-modal-info p {
            font-size: 0.86rem;
            color: #94a3b8;
            max-width: 560px;
        }
        .arch-modal-nav {
            display: flex;
            gap: 0.5rem;
        }
        .arch-modal-nav button {
            background: #172033;
            border: 1px solid #2c3b54;
            color: #f8fafc;
            padding: 0.5rem 0.9rem;
            border-radius: 6px;
            font-size: 0.82rem;
            font-weight: 600;
            cursor: pointer;
        }
        .arch-modal-nav button:hover {
            border-color: #38bdf8;
            color: #38bdf8;
        }

        /* Below-the-fold Sections */
        .section-block {
            padding: 4.5rem 0;
            border-bottom: 1px solid var(--border-subtle);
        }
        .section-header {
            margin-bottom: 2.5rem;
        }
        .section-title {
            font-family: 'Archivo Black', 'Inter', sans-serif;
            font-size: 1.85rem;
            text-transform: uppercase;
            letter-spacing: -0.01em;
            color: var(--text-primary);
        }
        .exp-list {
            display: grid;
            gap: 1.5rem;
        }
        .exp-card {
            background: var(--bg-surface);
            border: 1px solid var(--border-subtle);
            border-radius: 10px;
            padding: 1.75rem;
            transition: border-color 0.2s;
        }
        .exp-card:hover {
            border-color: rgba(56, 189, 248, 0.45);
        }
        .exp-top {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-bottom: 0.9rem;
        }
        .exp-role {
            font-size: 1.15rem;
            font-weight: 700;
            color: var(--text-primary);
        }
        .exp-company {
            color: var(--accent-blue);
            font-size: 0.92rem;
            font-weight: 500;
        }
        .exp-period {
            font-size: 0.82rem;
            color: var(--text-secondary);
            border: 1px solid var(--border-subtle);
            padding: 0.25rem 0.75rem;
            border-radius: 999px;
        }
        .exp-card ul {
            padding-left: 1.2rem;
            color: var(--text-secondary);
            font-size: 0.94rem;
        }
        .exp-card li {
            margin-bottom: 0.4rem;
        }
        .projects-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 1.5rem;
        }
        .project-card {
            background: var(--bg-surface);
            border: 1px solid var(--border-subtle);
            border-radius: 10px;
            padding: 1.65rem;
            display: flex;
            flex-direction: column;
            gap: 0.65rem;
            transition: border-color 0.2s, transform 0.15s;
        }
        .project-card:hover {
            border-color: rgba(56, 189, 248, 0.45);
            transform: translateY(-2px);
        }
        .project-tag {
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            color: var(--accent-blue);
        }
        .project-card h3 {
            font-size: 1.05rem;
            font-weight: 700;
            color: var(--text-primary);
            line-height: 1.35;
        }
        .project-card p {
            font-size: 0.9rem;
            color: var(--text-secondary);
        }
        .skills-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 1.5rem;
        }
        .skill-box {
            background: var(--bg-surface);
            border: 1px solid var(--border-subtle);
            border-radius: 10px;
            padding: 1.5rem;
        }
        .skill-box h3 {
            font-size: 1rem;
            color: var(--text-primary);
            margin-bottom: 1rem;
        }
        .skill-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
        }
        .skill-tag {
            font-size: 0.82rem;
            color: var(--text-primary);
            background: rgba(56, 189, 248, 0.06);
            border: 1px solid var(--border-subtle);
            padding: 0.35rem 0.75rem;
            border-radius: 6px;
        }

        /* Contact Grid */
        .contact-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1.25rem;
        }
        .contact-card {
            background: var(--bg-surface);
            border: 1px solid var(--border-subtle);
            border-radius: 10px;
            padding: 1.4rem 1.5rem;
            text-decoration: none;
            display: flex;
            flex-direction: column;
            gap: 0.4rem;
            transition: border-color 0.2s, transform 0.15s;
        }
        .contact-card:hover {
            border-color: var(--accent-blue);
            transform: translateY(-2px);
        }
        .contact-label {
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.16em;
            text-transform: uppercase;
            color: var(--accent-blue);
        }
        .contact-value {
            font-size: 0.98rem;
            font-weight: 600;
            color: var(--text-primary);
            word-break: break-word;
            text-decoration: none;
        }
        .contact-sub {
            font-size: 0.8rem;
            color: var(--text-secondary);
        }
        .wa-link {
            margin-top: 0.25rem;
            font-size: 0.8rem;
            font-weight: 600;
            color: var(--accent-blue);
            text-decoration: none;
        }

        footer {
            padding: 2.5rem 0;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 1rem;
            color: var(--text-secondary);
            font-size: 0.85rem;
        }

        @media (max-width: 920px) {
            .hero-split {
                grid-template-columns: 1fr;
                gap: 2.5rem;
            }
            .profile-photo-img {
                max-width: 300px;
                max-height: 420px;
            }
            .nav-links {
                display: none;
            }
        }
    </style>
</head>
<body>
    <!-- Full-Width Top Navigation -->
    <header class="site-header">
        <div class="nav-inner">
            <a href="#" class="brand-lockup" aria-label="{{ data.name }}">
                <svg class="brand-monogram" viewBox="0 0 110 150" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M26 15 V110" stroke="currentColor" stroke-width="5.5" stroke-linecap="butt"/>
                    <circle cx="26" cy="122" r="3.4" fill="currentColor"/>
                    <path d="M88 15 V135" stroke="currentColor" stroke-width="5.5" stroke-linecap="butt"/>
                    <path d="M26 16 L49 52" stroke="currentColor" stroke-width="5.5" stroke-linecap="butt"/>
                    <path d="M51 64 L88 134" stroke="currentColor" stroke-width="5.5" stroke-linecap="butt"/>
                    <path d="M88 53 H36 C21 53 16 68 26 78 C36 88 64 93 64 113 C64 131 46 139 32 135 C27 133.5 25 131 23 129"
                          stroke="currentColor" stroke-width="5.5" stroke-linecap="butt" fill="none"/>
                </svg>
                <span class="brand-wordmark">{{ data.brand_text }}<span>.</span></span>
            </a>

            <div class="nav-right">
                <div class="nav-links">
                    <a href="#specialist" class="active">Specialist</a>
                    <a href="#skills">Expertise</a>
                    <a href="#projects">Projects</a>
                    <a href="#experience">Work</a>
                </div>
                <a href="#contact" class="btn-contact-nav">Get in touch &#8599;</a>
                <button class="theme-toggle" id="themeToggle" aria-label="Toggle color theme" title="Toggle light/dark mode">&#9788;</button>
            </div>
        </div>
    </header>

    <div class="wrapper">
        <!-- Two-Column Hero Section -->
        <section id="specialist" class="hero-split">
            <!-- Left Column: Frameless Transparent Portrait + Horizontal Line + Name + Location -->
            <div class="hero-left-col">
                <img id="profilePhoto"
                     class="profile-photo-img"
                     src="{{ data.photo_url }}"
                     alt="{{ data.name }}"
                     onerror="this.style.display='none';">
                <div class="identity-block">
                    <h2>{{ data.name }}</h2>
                    <div class="location-upper">{{ data.location_upper }}</div>
                </div>
            </div>

            <!-- Right Column: Headline, Bio, Action Buttons, Education Accordion, Reel + Architecture Gallery -->
            <div class="hero-right-col">
                <div class="eyebrow">{{ data.eyebrow }}</div>
                <h1 class="hero-headline">
                    <span class="line-white">{{ data.headline_top }}</span>
                    <span class="line-blue">{{ data.headline_bottom }}</span>
                </h1>

                <p class="hero-bio">{{ data.bio_p1 }}</p>
                <p class="hero-bio">{{ data.bio_p2 }}</p>

                <div class="hero-actions">
                    <a href="/resume/it" target="_blank" rel="noopener" class="btn-primary">IT &amp; Surveillance Resume &#8599;</a>
                    <a href="/resume/hse" target="_blank" rel="noopener" class="btn-outline">HSE Safety Resume &#8599;</a>
                </div>

                <!-- Education and certifications accordion -->
                <details class="edu-accordion">
                    <summary>
                        <span class="arrow">&#9654;</span>
                        Education and certifications
                    </summary>
                    <div class="accordion-body">
                        {% for edu in data.education %}
                        <div class="edu-item">
                            <h4>{{ edu.degree }}</h4>
                            <div class="inst">{{ edu.institution }}</div>
                            <p>{{ edu.details }}</p>
                        </div>
                        {% endfor %}

                        <div class="edu-item">
                            <h4>HSE &amp; Technical Certifications</h4>
                            <div class="cert-pills">
                                {% for cert in data.certifications %}
                                <span class="cert-pill">{{ cert }}</span>
                                {% endfor %}
                            </div>
                        </div>
                    </div>
                </details>

                <!-- Watch portfolio reel & System Architecture Gallery -->
                <details class="reel-card">
                    <summary>
                        <div class="reel-left">
                            <div class="play-circle">&#9654;</div>
                            <div>
                                <div class="reel-title">System Architecture &amp; Deployment Gallery</div>
                                <div class="reel-sub">Click to inspect IP CCTV, Access Control &amp; HSE topology diagrams</div>
                            </div>
                        </div>
                        <span class="reel-chevron">&#8964;</span>
                    </summary>
                    <div class="reel-body">
                        <div class="gallery-grid">
                            <button type="button" class="gallery-thumb" onclick="openArchModal(0)">
                                <svg viewBox="0 0 240 120" fill="none">
                                    <rect x="12" y="16" width="54" height="24" rx="4" stroke="#38bdf8" stroke-width="1.5"/>
                                    <text x="39" y="31" fill="#e2e8f0" font-size="8" text-anchor="middle">IP CCTV</text>
                                    <rect x="12" y="48" width="54" height="24" rx="4" stroke="#38bdf8" stroke-width="1.5"/>
                                    <text x="39" y="63" fill="#e2e8f0" font-size="8" text-anchor="middle">PTZ / NVR</text>
                                    <rect x="95" y="32" width="54" height="28" rx="4" stroke="#34d399" stroke-width="1.5"/>
                                    <text x="122" y="49" fill="#e2e8f0" font-size="8" text-anchor="middle">PoE VLAN</text>
                                    <rect x="176" y="32" width="52" height="28" rx="4" stroke="#f59e0b" stroke-width="1.5"/>
                                    <text x="202" y="49" fill="#e2e8f0" font-size="8" text-anchor="middle">VMS/SIMS</text>
                                    <line x1="66" y1="28" x2="95" y2="42" stroke="#64748b" stroke-width="1.3"/>
                                    <line x1="66" y1="60" x2="95" y2="50" stroke="#64748b" stroke-width="1.3"/>
                                    <line x1="149" y1="46" x2="176" y2="46" stroke="#64748b" stroke-width="1.3"/>
                                </svg>
                                <span class="gallery-thumb-meta">TOPOLOGY 01</span>
                                <span class="gallery-thumb-title">Enterprise IP CCTV &amp; VLAN Core</span>
                            </button>

                            <button type="button" class="gallery-thumb" onclick="openArchModal(1)">
                                <svg viewBox="0 0 240 120" fill="none">
                                    <rect x="12" y="20" width="56" height="24" rx="4" stroke="#38bdf8" stroke-width="1.5"/>
                                    <text x="40" y="35" fill="#e2e8f0" font-size="8" text-anchor="middle">FCT Term</text>
                                    <rect x="12" y="74" width="56" height="24" rx="4" stroke="#38bdf8" stroke-width="1.5"/>
                                    <text x="40" y="89" fill="#e2e8f0" font-size="8" text-anchor="middle">Intercom</text>
                                    <rect x="94" y="46" width="54" height="28" rx="4" stroke="#a78bfa" stroke-width="1.5"/>
                                    <text x="121" y="63" fill="#e2e8f0" font-size="8" text-anchor="middle">Controller</text>
                                    <rect x="174" y="20" width="54" height="24" rx="4" stroke="#34d399" stroke-width="1.5"/>
                                    <text x="201" y="35" fill="#e2e8f0" font-size="8" text-anchor="middle">SpeedGate</text>
                                    <rect x="174" y="74" width="54" height="24" rx="4" stroke="#f87171" stroke-width="1.5"/>
                                    <text x="201" y="89" fill="#e2e8f0" font-size="8" text-anchor="middle">LPA-119</text>
                                    <line x1="68" y1="32" x2="94" y2="55" stroke="#64748b" stroke-width="1.3"/>
                                    <line x1="68" y1="86" x2="94" y2="65" stroke="#64748b" stroke-width="1.3"/>
                                    <line x1="148" y1="55" x2="174" y2="32" stroke="#64748b" stroke-width="1.3"/>
                                    <line x1="148" y1="65" x2="174" y2="86" stroke="#64748b" stroke-width="1.3"/>
                                </svg>
                                <span class="gallery-thumb-meta">TOPOLOGY 02</span>
                                <span class="gallery-thumb-title">Speed Gates, Biometrics &amp; Voice Alarm</span>
                            </button>

                            <button type="button" class="gallery-thumb" onclick="openArchModal(2)">
                                <svg viewBox="0 0 240 120" fill="none">
                                    <rect x="14" y="44" width="52" height="32" rx="4" stroke="#f59e0b" stroke-width="1.5"/>
                                    <text x="40" y="63" fill="#e2e8f0" font-size="8" text-anchor="middle">Risk Audit</text>
                                    <rect x="94" y="44" width="52" height="32" rx="4" stroke="#38bdf8" stroke-width="1.5"/>
                                    <text x="120" y="63" fill="#e2e8f0" font-size="8" text-anchor="middle">PTW &amp; PPE</text>
                                    <rect x="174" y="44" width="52" height="32" rx="4" stroke="#34d399" stroke-width="1.5"/>
                                    <text x="200" y="63" fill="#e2e8f0" font-size="8" text-anchor="middle">Zero Harm</text>
                                    <line x1="66" y1="60" x2="94" y2="60" stroke="#64748b" stroke-width="1.5"/>
                                    <line x1="146" y1="60" x2="174" y2="60" stroke="#64748b" stroke-width="1.5"/>
                                </svg>
                                <span class="gallery-thumb-meta">WORKFLOW 03</span>
                                <span class="gallery-thumb-title">NEBOSH Site Safety &amp; Audit Pipeline</span>
                            </button>
                        </div>
                        <p style="font-size:0.8rem; color:#94a3b8;">Select any diagram above to launch the interactive architecture viewer.</p>
                    </div>
                </details>
            </div>
        </section>

        <!-- Expertise / Skills Section -->
        <section id="skills" class="section-block">
            <div class="section-header">
                <div class="eyebrow">EXPERTISE</div>
                <h2 class="section-title">Core Competencies</h2>
            </div>

            <div class="skills-grid">
                {% for category, items in data.skills.items() %}
                <div class="skill-box">
                    <h3>{{ category }}</h3>
                    <div class="skill-tags">
                        {% for skill in items %}
                        <span class="skill-tag">{{ skill }}</span>
                        {% endfor %}
                    </div>
                </div>
                {% endfor %}
            </div>
        </section>

        <!-- Key Projects & System Highlights Section -->
        <section id="projects" class="section-block">
            <div class="section-header">
                <div class="eyebrow">DEPLOYMENTS &amp; SYSTEMS</div>
                <h2 class="section-title">Project &amp; System Highlights</h2>
            </div>

            <div class="projects-grid">
                {% for proj in data.projects %}
                <div class="project-card">
                    <span class="project-tag">{{ proj.tag }}</span>
                    <h3>{{ proj.title }}</h3>
                    <p>{{ proj.description }}</p>
                </div>
                {% endfor %}
            </div>
        </section>

        <!-- Work Experience / Journey Section -->
        <section id="experience" class="section-block">
            <div id="journey" class="section-header">
                <div class="eyebrow">WORK &amp; JOURNEY</div>
                <h2 class="section-title">Experience</h2>
            </div>

            <div class="exp-list">
                {% for job in data.experience %}
                <div class="exp-card" {% if 'Safety' in job.role %}id="hse-experience"{% endif %}>
                    <div class="exp-top">
                        <div>
                            <div class="exp-role">{{ job.role }}</div>
                            <div class="exp-company">{{ job.company }} &bull; {{ job.location }}</div>
                        </div>
                        <div class="exp-period">{{ job.period }}</div>
                    </div>
                    <ul>
                        {% for item in job.highlights %}
                        <li>{{ item }}</li>
                        {% endfor %}
                    </ul>
                </div>
                {% endfor %}
            </div>
        </section>

        <!-- Contact Details Section -->
        <section id="contact" class="section-block">
            <div class="section-header">
                <div class="eyebrow">GET IN TOUCH</div>
                <h2 class="section-title">Contact Details</h2>
            </div>

            <div class="contact-grid">
                <a href="mailto:{{ data.contact.email }}" class="contact-card">
                    <span class="contact-label">Email &#8599;</span>
                    <span class="contact-value">{{ data.contact.email }}</span>
                    <span class="contact-sub">Direct email &amp; inquiries</span>
                </a>

                <div class="contact-card">
                    <span class="contact-label">Saudi Arabia (Call &amp; WhatsApp)</span>
                    <a href="tel:+{{ data.contact.whatsapp_sa }}" class="contact-value">{{ data.contact.phone_sa }}</a>
                    <span class="contact-sub">Al Khobar, Saudi Arabia</span>
                    <a href="https://wa.me/{{ data.contact.whatsapp_sa }}" target="_blank" rel="noopener" class="wa-link">Chat on WhatsApp &#8599;</a>
                </div>

                <div class="contact-card">
                    <span class="contact-label">India (Call &amp; WhatsApp)</span>
                    <a href="tel:+{{ data.contact.whatsapp_in }}" class="contact-value">{{ data.contact.phone_in }}</a>
                    <span class="contact-sub">Mangalore, Karnataka</span>
                    <a href="https://wa.me/{{ data.contact.whatsapp_in }}" target="_blank" rel="noopener" class="wa-link">Chat on WhatsApp &#8599;</a>
                </div>

                <div class="contact-card">
                    <span class="contact-label">Availability &amp; Mobility</span>
                    <span class="contact-value">{{ data.meta.availability }}</span>
                    <span class="contact-sub">{{ data.meta.mobility }}</span>
                    <span class="contact-sub">Languages: {{ data.meta.languages }}</span>
                </div>
            </div>
        </section>

        <!-- Footer -->
        <footer>
            <span>&copy; {{ data.name }} &bull; Al Khobar, Saudi Arabia &amp; Mangalore, India</span>
            <a href="#specialist" class="btn-outline">Back to top &#8593;</a>
        </footer>
    </div>

    <!-- Interactive Architecture Lightbox Modal -->
    <div id="archModal" class="arch-modal" onclick="if(event.target === this) closeArchModal()">
        <div class="arch-modal-card">
            <div class="arch-modal-top">
                <span id="archModalBadge" class="arch-modal-badge">ARCHITECTURE TOPOLOGY</span>
                <button type="button" class="arch-modal-close" onclick="closeArchModal()" aria-label="Close modal">&times;</button>
            </div>
            <div id="archModalCanvas" class="arch-modal-canvas"></div>
            <div class="arch-modal-footer">
                <div class="arch-modal-info">
                    <h3 id="archModalTitle"></h3>
                    <p id="archModalDesc"></p>
                </div>
                <div class="arch-modal-nav">
                    <button type="button" onclick="stepArchModal(-1)">&#8592; Prev</button>
                    <button type="button" onclick="stepArchModal(1)">Next &#8594;</button>
                </div>
            </div>
        </div>
    </div>

    <script>
        const toggleBtn = document.getElementById('themeToggle');
        toggleBtn.addEventListener('click', () => {
            document.body.classList.toggle('light-theme');
        });

        const ARCH_SLIDES = [
            {
                badge: "TOPOLOGY 01 • SURVEILLANCE & NETWORKING",
                title: "Enterprise IP CCTV, Segmented VLANs & VMS/SIMS Core",
                desc: "Edge IP & PTZ cameras (Hikvision, Dahua, CP Plus) powered via PoE managed switches over Cat6/Fiber trunks, isolated on dedicated surveillance VLANs with firewall rules feeding NVR storage and central VMS/SIMS monitoring.",
                svg: `<svg viewBox="0 0 760 300" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <rect x="24" y="34" width="165" height="58" rx="8" fill="#0d1726" stroke="#38bdf8" stroke-width="2"/>
                    <text x="106" y="59" fill="#f8fafc" font-size="13" font-weight="700" text-anchor="middle">Edge IP &amp; PTZ Cameras</text>
                    <text x="106" y="77" fill="#94a3b8" font-size="11" text-anchor="middle">Hikvision / Dahua / CP Plus</text>

                    <rect x="24" y="122" width="165" height="58" rx="8" fill="#0d1726" stroke="#38bdf8" stroke-width="2"/>
                    <text x="106" y="147" fill="#f8fafc" font-size="13" font-weight="700" text-anchor="middle">Analog-to-IP Encoders</text>
                    <text x="106" y="165" fill="#94a3b8" font-size="11" text-anchor="middle">Legacy Migration &amp; Calibration</text>

                    <rect x="24" y="210" width="165" height="58" rx="8" fill="#0d1726" stroke="#38bdf8" stroke-width="2"/>
                    <text x="106" y="235" fill="#f8fafc" font-size="13" font-weight="700" text-anchor="middle">Video Analytics Nodes</text>
                    <text x="106" y="253" fill="#94a3b8" font-size="11" text-anchor="middle">Line Crossing &amp; Motion Rules</text>

                    <rect x="285" y="96" width="190" height="108" rx="10" fill="#0d1f1c" stroke="#34d399" stroke-width="2"/>
                    <text x="380" y="132" fill="#f8fafc" font-size="14" font-weight="700" text-anchor="middle">Managed PoE Switch Core</text>
                    <text x="380" y="153" fill="#34d399" font-size="11" font-weight="600" text-anchor="middle">Cisco / Hikvision / TP-Link</text>
                    <text x="380" y="173" fill="#94a3b8" font-size="11" text-anchor="middle">VLAN Segmentation • Cat6 &amp; Fiber</text>
                    <text x="380" y="190" fill="#94a3b8" font-size="11" text-anchor="middle">Firewall ACLs • SADP / PuTTY</text>

                    <rect x="565" y="54" width="170" height="72" rx="8" fill="#1a160c" stroke="#f59e0b" stroke-width="2"/>
                    <text x="650" y="84" fill="#f8fafc" font-size="13" font-weight="700" text-anchor="middle">NVR / RAID Storage</text>
                    <text x="650" y="104" fill="#94a3b8" font-size="11" text-anchor="middle">Redundant Recording &amp; Health</text>

                    <rect x="565" y="174" width="170" height="72" rx="8" fill="#1a160c" stroke="#f59e0b" stroke-width="2"/>
                    <text x="650" y="204" fill="#f8fafc" font-size="13" font-weight="700" text-anchor="middle">VMS / SIMS &amp; Hik-Connect</text>
                    <text x="650" y="224" fill="#94a3b8" font-size="11" text-anchor="middle">SOC Wall &amp; Remote Auth</text>

                    <line x1="189" y1="63" x2="285" y2="128" stroke="#475569" stroke-width="2"/>
                    <line x1="189" y1="151" x2="285" y2="151" stroke="#475569" stroke-width="2"/>
                    <line x1="189" y1="239" x2="285" y2="174" stroke="#475569" stroke-width="2"/>
                    <line x1="475" y1="132" x2="565" y2="90" stroke="#475569" stroke-width="2"/>
                    <line x1="475" y1="168" x2="565" y2="210" stroke="#475569" stroke-width="2"/>
                </svg>`
            },
            {
                badge: "TOPOLOGY 02 • ACCESS CONTROL & AUDIO",
                title: "Speed Gates, Biometric Terminals & Voice Alarm Integration",
                desc: "Optical pedestrian speed gates, Hikvision FCT facial/biometric terminals, magnetic door locks, and gate intercoms interlocked with HI-POWER LPA-119 emergency voice evacuation and Spottune Stream commercial audio.",
                svg: `<svg viewBox="0 0 760 300" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <rect x="24" y="42" width="175" height="64" rx="8" fill="#0d1726" stroke="#38bdf8" stroke-width="2"/>
                    <text x="111" y="70" fill="#f8fafc" font-size="13" font-weight="700" text-anchor="middle">Hikvision FCT Terminals</text>
                    <text x="111" y="89" fill="#94a3b8" font-size="11" text-anchor="middle">Face / Card / Biometric Auth</text>

                    <rect x="24" y="194" width="175" height="64" rx="8" fill="#0d1726" stroke="#38bdf8" stroke-width="2"/>
                    <text x="111" y="222" fill="#f8fafc" font-size="13" font-weight="700" text-anchor="middle">Gate Intercoms &amp; Maglocks</text>
                    <text x="111" y="241" fill="#94a3b8" font-size="11" text-anchor="middle">Perimeter Entry &amp; Fail-Safe Relays</text>

                    <rect x="285" y="96" width="190" height="108" rx="10" fill="#171226" stroke="#a78bfa" stroke-width="2"/>
                    <text x="380" y="132" fill="#f8fafc" font-size="14" font-weight="700" text-anchor="middle">Access &amp; Alarm Controller</text>
                    <text x="380" y="153" fill="#a78bfa" font-size="11" font-weight="600" text-anchor="middle">TCP/IP • RS-485 • Dry Contacts</text>
                    <text x="380" y="173" fill="#94a3b8" font-size="11" text-anchor="middle">Fire Override &amp; Event Sync</text>
                    <text x="380" y="190" fill="#94a3b8" font-size="11" text-anchor="middle">SIMS Audit Logging</text>

                    <rect x="560" y="42" width="175" height="64" rx="8" fill="#0d1f1c" stroke="#34d399" stroke-width="2"/>
                    <text x="647" y="70" fill="#f8fafc" font-size="13" font-weight="700" text-anchor="middle">Optical Speed Gates</text>
                    <text x="647" y="89" fill="#94a3b8" font-size="11" text-anchor="middle">High-Throughput Lobby Lanes</text>

                    <rect x="560" y="194" width="175" height="64" rx="8" fill="#211014" stroke="#f87171" stroke-width="2"/>
                    <text x="647" y="222" fill="#f8fafc" font-size="13" font-weight="700" text-anchor="middle">Voice Alarm &amp; Audio</text>
                    <text x="647" y="241" fill="#94a3b8" font-size="11" text-anchor="middle">HI-POWER LPA-119 &amp; Spottune</text>

                    <line x1="199" y1="74" x2="285" y2="132" stroke="#475569" stroke-width="2"/>
                    <line x1="199" y1="226" x2="285" y2="168" stroke="#475569" stroke-width="2"/>
                    <line x1="475" y1="132" x2="560" y2="74" stroke="#475569" stroke-width="2"/>
                    <line x1="475" y1="168" x2="560" y2="226" stroke="#475569" stroke-width="2"/>
                </svg>`
            },
            {
                badge: "WORKFLOW 03 • HSE ENGINEERING & AUDITING",
                title: "NEBOSH IG1 Site Safety & Risk Control Pipeline",
                desc: "Structured construction and industrial safety lifecycle: pre-task hazard identification, scaffold & fall-protection inspection, daily toolbox talks, hazardous material disposal compliance, and root-cause incident auditing.",
                svg: `<svg viewBox="0 0 760 300" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <rect x="26" y="92" width="195" height="116" rx="10" fill="#1a160c" stroke="#f59e0b" stroke-width="2"/>
                    <text x="123" y="128" fill="#f8fafc" font-size="14" font-weight="700" text-anchor="middle">1. Hazard &amp; Risk Assessment</text>
                    <text x="123" y="150" fill="#f59e0b" font-size="11" font-weight="600" text-anchor="middle">JSA • Risk Categorization</text>
                    <text x="123" y="170" fill="#94a3b8" font-size="11" text-anchor="middle">HazMat Handling &amp; Disposal</text>
                    <text x="123" y="188" fill="#94a3b8" font-size="11" text-anchor="middle">Daily Toolbox Talks (TBT)</text>

                    <rect x="282" y="92" width="195" height="116" rx="10" fill="#0d1726" stroke="#38bdf8" stroke-width="2"/>
                    <text x="379" y="128" fill="#f8fafc" font-size="14" font-weight="700" text-anchor="middle">2. Field Control &amp; Permits</text>
                    <text x="379" y="150" fill="#38bdf8" font-size="11" font-weight="600" text-anchor="middle">Scaffold &amp; Fall Protection</text>
                    <text x="379" y="170" fill="#94a3b8" font-size="11" text-anchor="middle">Confined Space &amp; Hot Work</text>
                    <text x="379" y="188" fill="#94a3b8" font-size="11" text-anchor="middle">Behavior-Based Safety (BBS)</text>

                    <rect x="538" y="92" width="195" height="116" rx="10" fill="#0d1f1c" stroke="#34d399" stroke-width="2"/>
                    <text x="635" y="128" fill="#f8fafc" font-size="14" font-weight="700" text-anchor="middle">3. Audit &amp; Zero-Harm Review</text>
                    <text x="635" y="150" fill="#34d399" font-size="11" font-weight="600" text-anchor="middle">Internal Auditor Compliance</text>
                    <text x="635" y="170" fill="#94a3b8" font-size="11" text-anchor="middle">Incident Root-Cause Analysis</text>
                    <text x="635" y="188" fill="#94a3b8" font-size="11" text-anchor="middle">Statutory HSE Documentation</text>

                    <line x1="221" y1="150" x2="282" y2="150" stroke="#64748b" stroke-width="2.5"/>
                    <line x1="477" y1="150" x2="538" y2="150" stroke="#64748b" stroke-width="2.5"/>
                </svg>`
            }
        ];

        let currentArchIdx = 0;

        function renderArchModal() {
            const slide = ARCH_SLIDES[currentArchIdx];
            document.getElementById('archModalBadge').textContent = slide.badge;
            document.getElementById('archModalCanvas').innerHTML = slide.svg;
            document.getElementById('archModalTitle').textContent = slide.title;
            document.getElementById('archModalDesc').textContent = slide.desc;
        }

        function openArchModal(idx) {
            currentArchIdx = idx;
            renderArchModal();
            document.getElementById('archModal').classList.add('open');
        }

        function closeArchModal() {
            document.getElementById('archModal').classList.remove('open');
        }

        function stepArchModal(delta) {
            currentArchIdx = (currentArchIdx + delta + ARCH_SLIDES.length) % ARCH_SLIDES.length;
            renderArchModal();
        }

        document.addEventListener('keydown', (e) => {
            const modal = document.getElementById('archModal');
            if (!modal.classList.contains('open')) return;
            if (e.key === 'Escape') closeArchModal();
            if (e.key === 'ArrowRight') stepArchModal(1);
            if (e.key === 'ArrowLeft') stepArchModal(-1);
        });

        function removeOuterWhiteBackground(imgEl) {
            if (!imgEl || !imgEl.naturalWidth || imgEl.dataset.cutoutDone) return;
            const w = imgEl.naturalWidth;
            const h = imgEl.naturalHeight;
            const canvas = document.createElement('canvas');
            canvas.width = w;
            canvas.height = h;
            const ctx = canvas.getContext('2d');
            ctx.drawImage(imgEl, 0, 0);

            const imgData = ctx.getImageData(0, 0, w, h);
            const data = imgData.data;
            const visited = new Uint8Array(w * h);
            const queue = new Int32Array(w * h);
            let head = 0, tail = 0;

            function isBackdropWhite(idx) {
                const p = idx * 4;
                const r = data[p], g = data[p + 1], b = data[p + 2];
                const minC = Math.min(r, g, b);
                const maxC = Math.max(r, g, b);
                return minC >= 246 && (maxC - minC) <= 6;
            }

            function enqueue(idx) {
                if (idx >= 0 && idx < w * h && !visited[idx] && isBackdropWhite(idx)) {
                    visited[idx] = 1;
                    queue[tail++] = idx;
                }
            }

            for (let x = 0; x < w; x++) {
                enqueue(x);
            }
            for (let y = 0; y < h; y++) {
                enqueue(y * w);
                enqueue(y * w + (w - 1));
            }

            const startY = Math.floor(h * 0.62);
            const endY = Math.floor(h * 0.85);
            const midX = Math.floor(w * 0.5);
            for (let y = startY; y < endY; y++) {
                for (let dx = -12; dx <= 12; dx++) {
                    enqueue(y * w + (midX + dx));
                }
            }

            while (head < tail) {
                const idx = queue[head++];
                const x = idx % w;
                const y = (idx - x) / w;
                data[idx * 4 + 3] = 0;

                if (x > 0) enqueue(idx - 1);
                if (x < w - 1) enqueue(idx + 1);
                if (y > 0) enqueue(idx - w);
                if (y < h - 1) enqueue(idx + w);
            }

            for (let y = 1; y < h - 1; y++) {
                for (let x = 1; x < w - 1; x++) {
                    const idx = y * w + x;
                    if (data[idx * 4 + 3] === 255) {
                        const n1 = data[(idx - 1) * 4 + 3] === 0;
                        const n2 = data[(idx + 1) * 4 + 3] === 0;
                        const n3 = data[(idx - w) * 4 + 3] === 0;
                        const n4 = data[(idx + w) * 4 + 3] === 0;
                        if ((n1 || n2 || n3 || n4) && isBackdropWhite(idx)) {
                            data[idx * 4 + 3] = 0;
                        }
                    }
                }
            }

            ctx.putImageData(imgData, 0, 0);
            imgEl.dataset.cutoutDone = "1";
            imgEl.src = canvas.toDataURL('image/png');
        }

        const profilePhoto = document.getElementById('profilePhoto');
        if (profilePhoto.complete) {
            removeOuterWhiteBackground(profilePhoto);
        } else {
            profilePhoto.addEventListener('load', () => removeOuterWhiteBackground(profilePhoto));
        }
    </script>
</body>
</html>
"""

RESUME_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ data.name }} — {{ role_title }} Resume</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        body {
            background-color: #0f172a;
            color: #0f172a;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            line-height: 1.48;
            padding: 2rem 1rem;
        }
        .toolbar {
            max-width: 820px;
            margin: 0 auto 1.25rem auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 1rem;
            flex-wrap: wrap;
        }
        .toolbar a,
        .toolbar button {
            font-family: inherit;
            font-size: 0.88rem;
            font-weight: 600;
            padding: 0.65rem 1.15rem;
            border-radius: 6px;
            text-decoration: none;
            cursor: pointer;
            border: 1px solid #334155;
        }
        .btn-back {
            background: #1e293b;
            color: #f8fafc;
        }
        .btn-switch {
            background: transparent;
            color: #38bdf8;
            border-color: #38bdf8;
        }
        .btn-print {
            background: #38bdf8;
            color: #041019;
            border-color: #38bdf8;
        }
        .sheet {
            max-width: 820px;
            margin: 0 auto;
            background: #ffffff;
            padding: 2.15rem 2.65rem;
            border-radius: 8px;
            box-shadow: 0 20px 45px rgba(0, 0, 0, 0.45);
        }
        .resume-header {
            border-bottom: 2px solid #0f172a;
            padding-bottom: 0.95rem;
            margin-bottom: 1.05rem;
            display: flex;
            justify-content: space-between;
            align-items: stretch;
            gap: 1.25rem;
        }
        .header-main {
            flex: 1;
            min-width: 240px;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }
        .resume-header h1 {
            font-size: 1.78rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            line-height: 1.15;
            color: #0f172a;
        }
        .resume-header .subtitle {
            font-size: 0.88rem;
            font-weight: 700;
            color: #0284c7;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-top: 0.16rem;
            margin-bottom: 0.4rem;
        }
        .contact-lines {
            font-size: 0.81rem;
            color: #334155;
        }
        .contact-lines div {
            margin-bottom: 0.16rem;
        }
        .meta-strip {
            font-size: 0.79rem;
            color: #475569;
            margin-top: 0.15rem;
        }
        .passport-photo {
            width: 96px;
            height: 100%;
            min-height: 104px;
            max-height: 120px;
            object-fit: cover;
            object-position: top center;
            border: none;
            border-radius: 0;
            background: transparent;
            flex-shrink: 0;
            align-self: stretch;
        }
        .section {
            margin-bottom: 1.08rem;
        }
        .section-heading {
            font-size: 0.79rem;
            font-weight: 800;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            color: #0284c7;
            border-bottom: 1px solid #cbd5e1;
            padding-bottom: 0.28rem;
            margin-bottom: 0.62rem;
        }
        .summary-text {
            font-size: 0.87rem;
            color: #334155;
        }
        .job-item {
            margin-bottom: 0.85rem;
        }
        .job-row {
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            flex-wrap: wrap;
            gap: 0.5rem;
        }
        .job-title {
            font-size: 0.94rem;
            font-weight: 700;
            color: #0f172a;
        }
        .job-date {
            font-size: 0.79rem;
            font-weight: 600;
            color: #475569;
        }
        .job-company {
            font-size: 0.84rem;
            font-weight: 600;
            color: #0284c7;
            margin-bottom: 0.24rem;
        }
        .job-item ul {
            padding-left: 1.15rem;
            font-size: 0.84rem;
            color: #334155;
        }
        .job-item li {
            margin-bottom: 0.2rem;
        }
        .project-list {
            padding-left: 1.15rem;
            font-size: 0.84rem;
            color: #334155;
        }
        .project-list li {
            margin-bottom: 0.28rem;
        }
        .project-list strong {
            color: #0f172a;
        }
        .skills-list {
            display: grid;
            gap: 0.36rem;
            font-size: 0.84rem;
            color: #334155;
        }
        .skills-list strong {
            color: #0f172a;
        }
        .two-col {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.3rem;
        }
        .edu-row {
            margin-bottom: 0.48rem;
            font-size: 0.84rem;
        }
        .edu-row strong {
            display: block;
            color: #0f172a;
        }
        .cert-list {
            padding-left: 1.15rem;
            font-size: 0.81rem;
            color: #334155;
        }
        .cert-list li {
            margin-bottom: 0.18rem;
        }

        @media print {
            body {
                background: #ffffff;
                padding: 0;
            }
            .toolbar {
                display: none;
            }
            .sheet {
                box-shadow: none;
                padding: 0.38in;
                max-width: 100%;
            }
            .passport-photo {
                -webkit-print-color-adjust: exact;
                print-color-adjust: exact;
            }
        }
        @media (max-width: 680px) {
            .sheet {
                padding: 1.75rem 1.35rem;
            }
            .resume-header {
                flex-direction: column-reverse;
                align-items: flex-start;
            }
            .passport-photo {
                height: 110px;
                width: 90px;
            }
            .two-col {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="toolbar">
        <a href="/" class="btn-back">&#8592; Back to Portfolio</a>
        <div style="display:flex; gap:0.65rem; flex-wrap:wrap;">
            <a href="{{ switch_url }}" class="btn-switch">{{ switch_label }}</a>
            <button onclick="window.print()" class="btn-print">Download / Save as PDF</button>
        </div>
    </div>

    <div class="sheet">
        <div class="resume-header">
            <div class="header-main">
                <h1>{{ data.name }}</h1>
                <div class="subtitle">{{ role_title }}</div>
                <div class="contact-lines">
                    <div>{{ data.meta.mobility }}</div>
                    <div>{{ data.contact.email }} &bull; KSA: {{ data.contact.phone_sa }} &bull; IND: {{ data.contact.phone_in }}</div>
                    <div class="meta-strip"><strong>Availability:</strong> {{ data.meta.availability }} &bull; <strong>Languages:</strong> {{ data.meta.languages }}</div>
                </div>
            </div>
            <img src="{{ data.passport_photo_url }}"
                 alt="{{ data.name }} passport photo"
                 class="passport-photo"
                 onerror="this.style.display='none';">
        </div>

        <div class="section">
            <div class="section-heading">Professional Summary</div>
            <p class="summary-text">{{ summary }}</p>
        </div>

        <div class="section">
            <div class="section-heading">Work Experience</div>
            {% for job in ordered_experience %}
            <div class="job-item">
                <div class="job-row">
                    <span class="job-title">{{ job.role }}</span>
                    <span class="job-date">{{ job.period }}</span>
                </div>
                <div class="job-company">{{ job.company }} &bull; {{ job.location }}</div>
                <ul>
                    {% for item in job.highlights %}
                    <li>{{ item }}</li>
                    {% endfor %}
                </ul>
            </div>
            {% endfor %}
        </div>

        <div class="section">
            <div class="section-heading">Key Project &amp; System Highlights</div>
            <ul class="project-list">
                {% for proj in track_projects %}
                <li><strong>{{ proj.title }}:</strong> {{ proj.description }}</li>
                {% endfor %}
            </ul>
        </div>

        <div class="section">
            <div class="section-heading">Core Technical &amp; Safety Competencies</div>
            <div class="skills-list">
                {% for category, items in data.skills.items() %}
                <div><strong>{{ category }}:</strong> {{ items | join(', ') }}</div>
                {% endfor %}
            </div>
        </div>

        <div class="two-col">
            <div class="section">
                <div class="section-heading">Education</div>
                {% for edu in data.education %}
                <div class="edu-row">
                    <strong>{{ edu.degree }}</strong>
                    <span>{{ edu.institution }}</span>
                </div>
                {% endfor %}
            </div>

            <div class="section">
                <div class="section-heading">Certifications</div>
                <ul class="cert-list">
                    {% for cert in data.certifications %}
                    <li>{{ cert }}</li>
                    {% endfor %}
                </ul>
            </div>
        </div>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE, data=PROFILE_DATA)

@app.route("/resume/it")
def resume_it():
    ordered = sorted(PROFILE_DATA["experience"], key=lambda j: 0 if j["track"] == "it" else 1)
    track_projects = [p for p in PROFILE_DATA["projects"] if p["track"] == "it"]
    return render_template_string(
        RESUME_TEMPLATE,
        data=PROFILE_DATA,
        role_title="Network & Surveillance Technician",
        summary=PROFILE_DATA["it_summary"],
        ordered_experience=ordered,
        track_projects=track_projects,
        switch_url="/resume/hse",
        switch_label="Switch to HSE Resume"
    )

@app.route("/resume/hse")
def resume_hse():
    ordered = sorted(PROFILE_DATA["experience"], key=lambda j: 0 if j["track"] == "hse" else 1)
    track_projects = [p for p in PROFILE_DATA["projects"] if p["track"] == "hse"]
    return render_template_string(
        RESUME_TEMPLATE,
        data=PROFILE_DATA,
        role_title="HSE Safety Officer & Engineer",
        summary=PROFILE_DATA["hse_summary"],
        ordered_experience=ordered,
        track_projects=track_projects,
        switch_url="/resume/it",
        switch_label="Switch to IT & Surveillance Resume"
    )

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
