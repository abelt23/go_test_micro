from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# --- Arabic Font Setup (Optional) ---
# Uncomment and adjust if you have an Arabic-compatible .ttf font file
# placed in the same directory as this script.
# For example, if your font file is 'arabic_font.ttf':
# try:
#     pdfmetrics.registerFont(TTFont('ArabicFont', 'arabic_font.ttf'))
#     # If the font has proper RTL shaping, you might need to use its full name
#     # or a specific variant. For basic use, 'ArabicFont' is fine.
#     # For advanced Arabic text shaping, you might need 'reportlab-rle' or similar.
#     styles.add(ParagraphStyle(name='ArabicText', alignment=TA_RIGHT, fontSize=10, leading=12, fontName='ArabicFont'))
# except Exception as e:
#     print(f"Warning: Could not register Arabic font. Arabic text might not display correctly. Error: {e}")
#     # Fallback to Helvetica if Arabic font cannot be registered
#     styles.add(ParagraphStyle(name='ArabicText', alignment=TA_RIGHT, fontSize=10, leading=12, fontName='Helvetica'))

def generate_visa_pdf(output_filename="generated_uae_visa.pdf"):
    """
    Generates a PDF document resembling the UAE visa, including image placeholders.
    """
    doc = SimpleDocTemplate(output_filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Define a custom style for Arabic text.
    # It will use Helvetica by default if a specific Arabic font isn't registered.
    # To enable proper Arabic text rendering, uncomment the Arabic Font Setup section above
    # and provide a .ttf file with Arabic support.
    styles.add(ParagraphStyle(name='ArabicText', alignment=TA_RIGHT, fontSize=10, leading=12, fontName='Helvetica'))

    # --- Header Section (Now an Image) ---
    try:
        # Assuming the provided image is named 'image_37437b.png'
        header_image = Image("image_header.png", width=7.5*inch, height=2.0*inch) # Adjust width/height as needed
        story.append(header_image)
    except FileNotFoundError:
        story.append(Paragraph("<b>[HEADER IMAGE PLACEHOLDER - image_37437b.png not found]</b>", styles['Normal']))
    story.append(Spacer(1, 0.2 * inch)) # Add some space after the header image


    # --- Barcode and Numbers Section (Now an Image) ---
    try:
        # Assuming the provided barcode image is named 'image_3488be.png'
        barcode_image = Image("image_3488be.png", width=4.0*inch, height=1.0*inch) # Adjust width/height as needed
        story.append(barcode_image)
    except FileNotFoundError:
        story.append(Paragraph("<b>[BARCODE IMAGE PLACEHOLDER - image_3488be.png not found]</b>", styles['Normal']))
    story.append(Spacer(1, 0.2 * inch)) # Add some space after the barcode image

    # The following text elements are now part of the barcode image and are removed:
    # story.append(Paragraph("224 2018 2 88 3075/1", styles['Normal']))
    # story.append(Paragraph("*0 2 1 5 2 2 0 2 5 0 7 0 0 4 4 8 30*", styles['Normal']))
    # story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("سياحة - سفرة - 60 يوم", styles['ArabicText']))
    story.append(Paragraph("United Arab Emirates", styles['Normal']))
    story.append(Paragraph("Tourism - Single - 60 Days", styles['Normal']))
    story.append(Spacer(1, 0.1 * inch))

    # --- Entry Permit Details ---
    story.append(Paragraph("ENTRY PERMIT NO: 152/2025/7/0044830", styles['Normal']))
    story.append(Paragraph("Date & Place Of Issue: 18-06-2025 Dubai", styles['Normal']))
    story.append(Paragraph("Valid Until: 16-08-2025", styles['Normal']))
    story.append(Paragraph("U.I.D. No: 85835186", styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("Allowed to enter U.A.E to:", styles['Normal']))
    story.append(Spacer(1, 0.1 * inch))

    # --- Personal Information ---
    # Placeholder for passport photo (replace with actual image path if available)
    try:
        passport_photo = Image("1.png", width=1.5*inch, height=2*inch) # Assuming photo is 1.png
        story.append(passport_photo)
    except FileNotFoundError:
        story.append(Paragraph("<b>[PASSPORT PHOTO PLACEHOLDER - 1.png not found]</b>", styles['Normal']))
    story.append(Spacer(1, 0.1 * inch))

    story.append(Paragraph("Full Name: Mr. YUSUF JEBO AMAN", styles['Normal']))
    story.append(Paragraph("الاسم الكامل يوسف جيبو امان", styles['ArabicText']))
    story.append(Paragraph("Nationality: ETHIOPIA", styles['Normal']))
    story.append(Paragraph("الجنسية: اثيوبيا", styles['ArabicText']))
    story.append(Paragraph("Place of Birth: TICHO", styles['Normal']))
    story.append(Paragraph("مكان الميلاد: تيشو", styles['ArabicText']))
    story.append(Paragraph("Date of Birth: 19/03/1999", styles['Normal']))
    story.append(Paragraph("تاريخ الميلاد: 1999/03/19", styles['ArabicText']))
    story.append(Paragraph("Passport No: Normal/EQ2031908", styles['Normal']))
    story.append(Paragraph("رقم الجواز: EQ2031908 عادي", styles['ArabicText']))
    story.append(Paragraph("Profession: SALES REPRESENTATIVE", styles['Normal']))
    story.append(Paragraph("المهنة: مندوب مبيعات", styles['ArabicText']))
    story.append(Spacer(1, 0.2 * inch))

    # --- Sponsor Information ---
    story.append(Paragraph("Sponsor", styles['h2']))
    story.append(Paragraph("Name: AL MUTEENA TOURISM (L.L.C)", styles['Normal']))
    story.append(Paragraph("الكفيل: المطينة للسياحة (ذ.م.م)", styles['ArabicText']))
    story.append(Paragraph("TEL: 042273377 P.O.BOX: 41007, 2/1/045452", styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))

    # --- Note and Smart Gates ---
    story.append(Paragraph("Note: The United Arab Emirates welcomes you and wishes you a happy stay. Please be sure to change your status or leave before the visa expires, so we can welcome you again", styles['Normal']))
    story.append(Paragraph("تنبيه ترحب بك دولة الامارات العربية العربية المتحدة و تتمني لك إقامة سعيدة و يرجي التأكد من تعديل الوضع او المغادرة قبل انتهاء فترة صلاحية التأشيرة لنتمكن من الترحيب بك مرة اخرى", styles['ArabicText']))
    story.append(Spacer(1, 0.1 * inch))
    story.append(Paragraph("Enjoy Using Smart Gates across Dubai airports", styles['Normal']))
    story.append(Paragraph("يمكنك التمتع بإستخدام البوابات الذكية عبر مطارات دبي", styles['ArabicText']))
    story.append(Spacer(1, 0.2 * inch))

    # --- Footer Details ---
    story.append(Paragraph("SMART GATE DXB", styles['h2']))
    story.append(Paragraph("18-06-2025 Dubai", styles['Normal']))
    story.append(Paragraph("2025-08-16", styles['Normal']))
    story.append(Spacer(1, 0.1 * inch))
    story.append(Paragraph("إذن دخول رقم", styles['ArabicText']))
    story.append(Paragraph("تاريخ ومحل الاصدار:", styles['ArabicText']))
    story.append(Paragraph("تاريخ صلاحية الدخول", styles['ArabicText']))
    story.append(Paragraph("الرقم الموحد", styles['ArabicText']))
    story.append(Paragraph("أجيز بدخول دولة الامارات العربية المتحدة الى:", styles['ArabicText']))
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("Director General of Residency & Foreigners Affairs", styles['Normal']))
    story.append(Paragraph("لتتواصل مع الإدارة يرجي الإتصال بخدمة أمر", styles['ArabicText']))
    story.append(Paragraph("For any inquiry please call AMER SERVICE", styles['Normal']))
    story.append(Paragraph("tel: 04-3139999/8005111", styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("استوفيت الرسوم", styles['ArabicText']))
    story.append(Paragraph("كن أمنا في مجتمعك تعامل مع الأمين خدمة امر", styles['ArabicText']))
    story.append(Paragraph("A safer neighbourhood is a safer home.", styles['Normal']))
    story.append(Paragraph("Toll free 8004888. www.alameen.ae", styles['Normal']))
    story.append(Spacer(1, 0.1 * inch))

    story.append(Paragraph("الإدارة العامة للإقامة وشؤون الأجانب", styles['ArabicText']))
    story.append(Paragraph("الأمين", styles['ArabicText']))
    story.append(Paragraph("تكاتف مجتمعي - أمن مستدام", styles['ArabicText']))
    story.append(Paragraph("Community Solowym Security", styles['Normal']))
    story.append(Paragraph("004", styles['Normal']))
    story.append(Paragraph("AL AMEEN", styles['Normal']))


    doc.build(story)
    print(f"PDF '{output_filename}' generated successfully.")

# --- Call the function to generate the PDF ---
generate_visa_pdf()

