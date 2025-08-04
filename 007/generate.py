from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, HRFlowable
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

def generate_visa_pdf(output_filename="simplified_uae_visa.pdf"):
    """
    Generates a simplified PDF document resembling the UAE visa.
    Note: This is a simplified version. Exact layout, fonts, images,
    and barcode generation would require more advanced techniques
    and specific asset files.
    """
    doc = SimpleDocTemplate(output_filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Define custom styles
    styles.add(ParagraphStyle(name='Title', alignment=TA_CENTER, fontSize=16, leading=20, fontName='Helvetica-Bold'))
    styles.add(ParagraphStyle(name='Heading1', alignment=TA_CENTER, fontSize=12, leading=14, fontName='Helvetica-Bold'))
    styles.add(ParagraphStyle(name='Heading2', alignment=TA_LEFT, fontSize=10, leading=12, fontName='Helvetica-Bold'))
    styles.add(ParagraphStyle(name='NormalText', alignment=TA_LEFT, fontSize=10, leading=12, fontName='Helvetica'))
    styles.add(ParagraphStyle(name='ArabicText', alignment=TA_RIGHT, fontSize=10, leading=12, fontName='Helvetica')) # Basic font for Arabic

    # --- Header Section ---
    story.append(Paragraph("MAXIMUM STAY 60 DAYS", styles['Heading2']))
    story.append(Spacer(1, 0.1 * inch))

    # Placeholder for the logo image (replace with actual image path if available)
    # If you have an image file, uncomment and replace 'path/to/your/logo.png'
    # try:
    #     logo = Image('path/to/your/logo.png', width=1.5*inch, height=1.5*inch)
    #     story.append(logo)
    #     story.append(Spacer(1, 0.1 * inch))
    # except FileNotFoundError:
    #     story.append(Paragraph("<b>[FEDERAL AUTHORITY LOGO PLACEHOLDER]</b>", styles['NormalText']))
    #     story.append(Spacer(1, 0.1 * inch))
    story.append(Paragraph("<b>[FEDERAL AUTHORITY LOGO PLACEHOLDER]</b>", styles['NormalText']))
    story.append(Spacer(1, 0.1 * inch))


    story.append(Paragraph("الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ", styles['ArabicText']))
    story.append(Paragraph("FEDERAL AUTHORITY FOR IDENTITY, CITIZENSHIP, CUSTOMS & PORT SECURITY", styles['NormalText']))
    story.append(Spacer(1, 0.05 * inch))
    story.append(Paragraph("الإدارة العامة للإقامة وشؤون الأجانب - دبي", styles['ArabicText']))
    story.append(Paragraph("GENERAL DIRECTORATE OF RESIDENCY AND FOREIGNERS AFFAIRS-DUBAI", styles['NormalText']))
    story.append(Spacer(1, 0.1 * inch))
    story.append(Paragraph("إذن دخول الكتروني - evisa", styles['ArabicText']))
    story.append(Paragraph("e-visa", styles['NormalText']))
    story.append(Spacer(1, 0.2 * inch))

    # --- Barcode and Numbers Section ---
    story.append(Paragraph("<b>[BARCODE PLACEHOLDER]</b>", styles['Heading1']))
    story.append(Paragraph("224 2018 2 88 3075/1", styles['NormalText']))
    story.append(Paragraph("*0 2 1 5 2 2 0 2 5 0 7 0 0 4 4 8 30*", styles['NormalText']))
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("سياحة - سفرة - 60 يوم", styles['ArabicText']))
    story.append(Paragraph("United Arab Emirates", styles['NormalText']))
    story.append(Paragraph("Tourism - Single - 60 Days", styles['NormalText']))
    story.append(Spacer(1, 0.1 * inch))

    # --- Entry Permit Details ---
    story.append(Paragraph("ENTRY PERMIT NO: 152/2025/7/0044830", styles['NormalText']))
    story.append(Paragraph("Date & Place Of Issue: 18-06-2025 Dubai", styles['NormalText']))
    story.append(Paragraph("Valid Until: 16-08-2025", styles['NormalText']))
    story.append(Paragraph("U.I.D. No: 85835186", styles['NormalText']))
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("Allowed to enter U.A.E to:", styles['NormalText']))
    story.append(Spacer(1, 0.1 * inch))

    # --- Personal Information ---
    # Placeholder for passport photo (replace with actual image path if available)
    # try:
    #     passport_photo = Image('path/to/your/passport_photo.png', width=1.5*inch, height=2*inch)
    #     story.append(passport_photo)
    #     story.append(Spacer(1, 0.1 * inch))
    # except FileNotFoundError:
    #     story.append(Paragraph("<b>[PASSPORT PHOTO PLACEHOLDER]</b>", styles['NormalText']))
    #     story.append(Spacer(1, 0.1 * inch))
    story.append(Paragraph("<b>[PASSPORT PHOTO PLACEHOLDER]</b>", styles['NormalText']))
    story.append(Spacer(1, 0.1 * inch))

    story.append(Paragraph("Full Name: Mr. YUSUF JEBO AMAN", styles['NormalText']))
    story.append(Paragraph("الاسم الكامل يوسف جيبو امان", styles['ArabicText']))
    story.append(Paragraph("Nationality: ETHIOPIA", styles['NormalText']))
    story.append(Paragraph("الجنسية: اثيوبيا", styles['ArabicText']))
    story.append(Paragraph("Place of Birth: TICHO", styles['NormalText']))
    story.append(Paragraph("مكان الميلاد: تيشو", styles['ArabicText']))
    story.append(Paragraph("Date of Birth: 19/03/1999", styles['NormalText']))
    story.append(Paragraph("تاريخ الميلاد: 1999/03/19", styles['ArabicText']))
    story.append(Paragraph("Passport No: Normal/EQ2031908", styles['NormalText']))
    story.append(Paragraph("رقم الجواز: EQ2031908 عادي", styles['ArabicText']))
    story.append(Paragraph("Profession: SALES REPRESENTATIVE", styles['NormalText']))
    story.append(Paragraph("المهنة: مندوب مبيعات", styles['ArabicText']))
    story.append(Spacer(1, 0.2 * inch))

    # --- Sponsor Information ---
    story.append(Paragraph("Sponsor", styles['Heading2']))
    story.append(Paragraph("Name: AL MUTEENA TOURISM (L.L.C)", styles['NormalText']))
    story.append(Paragraph("الكفيل: المطينة للسياحة (ذ.م.م)", styles['ArabicText']))
    story.append(Paragraph("TEL: 042273377 P.O.BOX: 41007, 2/1/045452", styles['NormalText']))
    story.append(Spacer(1, 0.2 * inch))

    # --- Note and Smart Gates ---
    story.append(Paragraph("Note: The United Arab Emirates welcomes you and wishes you a happy stay. Please be sure to change your status or leave before the visa expires, so we can welcome you again", styles['NormalText']))
    story.append(Paragraph("تنبيه ترحب بك دولة الامارات العربية العربية المتحدة و تتمني لك إقامة سعيدة و يرجي التأكد من تعديل الوضع او المغادرة قبل انتهاء فترة صلاحية التأشيرة لنتمكن من الترحيب بك مرة اخرى", styles['ArabicText']))
    story.append(Spacer(1, 0.1 * inch))
    story.append(Paragraph("Enjoy Using Smart Gates across Dubai airports", styles['NormalText']))
    story.append(Paragraph("يمكنك التمتع بإستخدام البوابات الذكية عبر مطارات دبي", styles['ArabicText']))
    story.append(Spacer(1, 0.2 * inch))

    # --- Footer Details ---
    story.append(Paragraph("SMART GATE DXB", styles['Heading2']))
    story.append(Paragraph("18-06-2025 Dubai", styles['NormalText']))
    story.append(Paragraph("2025-08-16", styles['NormalText']))
    story.append(Spacer(1, 0.1 * inch))
    story.append(Paragraph("إذن دخول رقم", styles['ArabicText']))
    story.append(Paragraph("تاريخ ومحل الاصدار:", styles['ArabicText']))
    story.append(Paragraph("تاريخ صلاحية الدخول", styles['ArabicText']))
    story.append(Paragraph("الرقم الموحد", styles['ArabicText']))
    story.append(Paragraph("أجيز بدخول دولة الامارات العربية المتحدة الى:", styles['ArabicText']))
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("Director General of Residency & Foreigners Affairs", styles['NormalText']))
    story.append(Paragraph("لتتواصل مع الإدارة يرجي الإتصال بخدمة أمر", styles['ArabicText']))
    story.append(Paragraph("For any inquiry please call AMER SERVICE", styles['NormalText']))
    story.append(Paragraph("tel: 04-3139999/8005111", styles['NormalText']))
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("استوفيت الرسوم", styles['ArabicText']))
    story.append(Paragraph("كن أمنا في مجتمعك تعامل مع الأمين خدمة امر", styles['ArabicText']))
    story.append(Paragraph("A safer neighbourhood is a safer home.", styles['NormalText']))
    story.append(Paragraph("Toll free 8004888. www.alameen.ae", styles['NormalText']))
    story.append(Spacer(1, 0.1 * inch))

    story.append(Paragraph("الإدارة العامة للإقامة وشؤون الأجانب", styles['ArabicText']))
    story.append(Paragraph("الأمين", styles['ArabicText']))
    story.append(Paragraph("تكاتف مجتمعي - أمن مستدام", styles['ArabicText']))
    story.append(Paragraph("Community Solowym Security", styles['NormalText']))
    story.append(Paragraph("004", styles['NormalText']))
    story.append(Paragraph("AL AMEEN", styles['NormalText']))


    doc.build(story)
    print(f"PDF '{output_filename}' generated successfully (simplified version).")

# To run the code and generate the PDF:
# generate_visa_pdf()

