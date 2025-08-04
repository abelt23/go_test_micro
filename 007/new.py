from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# --- Arabic Font Setup (CRITICAL FOR ARABIC DISPLAY) ---
# IMPORTANT: For Arabic text to display correctly, you MUST:
# 1. Obtain an Arabic-compatible TrueType Font (.ttf) file (e.g., 'arial.ttf', 'NotoSansArabic-Regular.ttf').
#    You can often find these fonts online or they might be included with your operating system.
# 2. Place this .ttf file in the same directory as this Python script.
# 3. Uncomment the following 'try-except' block and replace 'your_arabic_font.ttf'
#    with the actual filename of your Arabic font.
# 4. The 'ArabicText' ParagraphStyle below will then use this registered font.

ARABIC_FONT_NAME = 'Helvetica' # Default fallback font. Arabic will NOT render correctly with this.

# try:
#     # Replace 'your_arabic_font.ttf' with the actual name of your Arabic font file
#     pdfmetrics.registerFont(TTFont('ArabicFont', 'your_arabic_font.ttf'))
#     ARABIC_FONT_NAME = 'ArabicFont'
#     print("Arabic font registered successfully. Ensure 'your_arabic_font.ttf' is present.")
# except Exception as e:
#     print(f"ERROR: Could not register Arabic font. Arabic text will NOT display correctly. Error: {e}")
#     print("Please ensure you have an Arabic-compatible .ttf file and its path is correct.")


def generate_visa_pdf(output_filename="generated_uae_visa.pdf"):
    """
    Generates a PDF document resembling the UAE visa, with enhanced alignment
    and font adjustments based on the provided reference image.
    """
    doc = SimpleDocTemplate(output_filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Define custom styles and modify existing ones for better visual match
    styles.add(ParagraphStyle(name='ArabicText', alignment=TA_RIGHT, fontSize=9, leading=11, fontName=ARABIC_FONT_NAME))
    styles.add(ParagraphStyle(name='NormalSmall', alignment=TA_LEFT, fontSize=9, leading=11, fontName='Helvetica'))
    styles.add(ParagraphStyle(name='NormalBoldSmall', alignment=TA_LEFT, fontSize=9, leading=11, fontName='Helvetica-Bold'))
    styles.add(ParagraphStyle(name='CenteredNormal', alignment=TA_CENTER, fontSize=10, leading=12, fontName='Helvetica'))
    styles.add(ParagraphStyle(name='HeaderTitle', alignment=TA_CENTER, fontSize=10, leading=12, fontName='Helvetica-Bold')) # New style for the text header
    
    # Modify default 'Normal' style
    styles['Normal'].fontSize = 9
    styles['Normal'].leading = 11
    styles['h2'].fontSize = 11 # Adjust heading size

    # --- Header Section - Part 1 (Text: "MAXIMUM STAY 60 DAYS") ---
    # To align with image_header.png, we'll use a table with a fixed width
    # matching the image width and center the table.
    header_text_width = letter[0] - 1.0*inch # This matches the width of image_header.png
    header_text_table_data = [[Paragraph("MAXIMUM STAY 60 DAYS", styles['HeaderTitle'])]]
    header_text_table = Table(header_text_table_data, colWidths=[header_text_width])
    header_text_table.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        # Add the blue broken box border - Corrected by adding a line cap (0 for butt)
        ('GRID', (0,0), (-1,-1), 1, colors.blue, 0, [1,1]) 
    ]))
    story.append(header_text_table)
    story.append(Spacer(1, 0.05 * inch)) # Small space after text header


    # --- Header Section - Part 2 (image_header.png) ---
    try:
        # This image should contain the logos and authority text
        header_image = Image("image_header.png", width=letter[0] - 1.0*inch, height=1.4*inch) # Adjusted height
        header_image.hAlign = 'CENTER'
        story.append(header_image)
    except FileNotFoundError:
        story.append(Paragraph("<b>[HEADER PART 2 IMAGE PLACEHOLDER - image_header.png not found]</b>", styles['NormalBoldSmall']))
    story.append(Spacer(1, 0.05 * inch)) # Reduced space after header


    # --- Barcode Section (bar.png) ---
    try:
        # Adjusted width and height for barcode
        barcode_image = Image("bar.png", width=4.5*inch, height=0.7*inch) # Fine-tuned size
        barcode_image.hAlign = 'CENTER'
        story.append(barcode_image)
    except FileNotFoundError:
        story.append(Paragraph("<b>[BARCODE IMAGE PLACEHOLDER - bar.png not found]</b>", styles['NormalBoldSmall']))
    story.append(Spacer(1, 0.05 * inch)) # Reduced space after barcode


    # --- Tourism Info (Aligned with two columns) ---
    tourism_data = [
        [Paragraph("Tourism - Single - 60 Days", styles['NormalSmall']), Paragraph("سياحة - سفرة - 60 يوم", styles['ArabicText'])]
    ]
    # Adjusting column widths to push Arabic further right and align with original
    tourism_table = Table(tourism_data, colWidths=[3.0*inch, 4.0*inch])
    tourism_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (0,0), (0,0), 'LEFT'),
        ('ALIGN', (1,0), (1,0), 'RIGHT'),
        ('LEFTPADDING', (0,0), (0,0), 0),
        ('RIGHTPADDING', (1,0), (1,0), 0),
    ]))
    story.append(tourism_table)
    story.append(Spacer(1, 0.1 * inch))


    # --- Passport Photo and Entry Permit Details (Table Layout) ---
    data = []

    passport_photo_cell = None
    try:
        passport_photo = Image("person.png", width=1.1*inch, height=1.4*inch) # Slightly smaller photo
        passport_photo_cell = passport_photo
    except FileNotFoundError:
        passport_photo_cell = Paragraph("<b>[PHOTO PLACEHOLDER - person.png not found]</b>", styles['NormalBoldSmall'])

    entry_permit_details_left = [
        Paragraph("ENTRY PERMIT NO: 152/2025/7/0044830", styles['NormalSmall']),
        Paragraph("Date & Place Of Issue: 18-06-2025 Dubai", styles['NormalSmall']),
        Paragraph("Valid Until: 16-08-2025", styles['NormalSmall']),
        Paragraph("U.I.D. No: 85835186", styles['NormalSmall']),
        Spacer(1, 0.05 * inch),
        Paragraph("Allowed to enter U.A.E to:", styles['NormalSmall']),
    ]

    entry_permit_details_right = [
        Paragraph("إذن دخول رقم", styles['ArabicText']),
        Paragraph("تاريخ ومحل الاصدار: 2025-06-18 دبي", styles['ArabicText']),
        Paragraph("تاريخ صلاحية الدخول: 2025-08-16", styles['ArabicText']),
        Paragraph("الرقم الموحد: 85835186", styles['ArabicText']),
        Spacer(1, 0.05 * inch),
        Paragraph("أجيز بدخول دولة الامارات العربية المتحدة الى:", styles['ArabicText']),
    ]
    
    # Using a 3-column table: Photo | English Details | Arabic Details
    table_col_widths = [1.3 * inch, 3.0 * inch, 3.0 * inch] # Adjusted widths
    
    data.append([passport_photo_cell, entry_permit_details_left, entry_permit_details_right])

    table = Table(data, colWidths=table_col_widths)
    table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (1,0), (1,0), 0.1 * inch),
        ('RIGHTPADDING', (0,0), (0,0), 0),
        ('LEFTPADDING', (2,0), (2,0), 0.1 * inch),
        ('RIGHTPADDING', (2,0), (2,0), 0),
    ]))
    story.append(table)
    story.append(Spacer(1, 0.1 * inch))


    # --- Personal Information (Aligned with two columns) ---
    personal_info_data = [
        [Paragraph("Full Name: Mr. YUSUF JEBO AMAN", styles['NormalSmall']), Paragraph("الاسم الكامل يوسف جيبو امان", styles['ArabicText'])],
        [Paragraph("Nationality: ETHIOPIA", styles['NormalSmall']), Paragraph("الجنسية: اثيوبيا", styles['ArabicText'])],
        [Paragraph("Place of Birth: TICHO", styles['NormalSmall']), Paragraph("مكان الميلاد: تيشو", styles['ArabicText'])],
        [Paragraph("Date of Birth: 19/03/1999", styles['NormalSmall']), Paragraph("تاريخ الميلاد: 1999/03/19", styles['ArabicText'])],
        [Paragraph("Passport No: Normal/EQ2031908", styles['NormalSmall']), Paragraph("رقم الجواز: EQ2031908 عادي", styles['ArabicText'])],
        [Paragraph("Profession: SALES REPRESENTATIVE", styles['NormalSmall']), Paragraph("المهنة: مندوب مبيعات", styles['ArabicText'])],
    ]
    personal_info_table = Table(personal_info_data, colWidths=[3.5*inch, 3.5*inch]) # Adjusted widths
    personal_info_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (0,0), (0,0), 'LEFT'),
        ('ALIGN', (1,0), (1,0), 'RIGHT'),
        ('LEFTPADDING', (0,0), (0,0), 0),
        ('RIGHTPADDING', (1,0), (1,0), 0),
    ]))
    story.append(personal_info_table)
    story.append(Spacer(1, 0.2 * inch))


    # --- Sponsor Information (Aligned with two columns) ---
    story.append(Paragraph("Sponsor", styles['h2']))
    sponsor_data = [
        [Paragraph("Name: AL MUTEENA TOURISM (L.L.C)", styles['NormalSmall']), Paragraph("الكفيل: المطينة للسياحة (ذ.م.م)", styles['ArabicText'])],
        [Paragraph("TEL: 042273377 P.O.BOX: 41007, 2/1/045452", styles['NormalSmall']), Paragraph("", styles['ArabicText'])], # Arabic for Address not provided
    ]
    sponsor_table = Table(sponsor_data, colWidths=[4.0*inch, 3.0*inch]) # Adjusted widths
    sponsor_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (0,0), (0,0), 'LEFT'),
        ('ALIGN', (1,0), (1,0), 'RIGHT'),
        ('LEFTPADDING', (0,0), (0,0), 0),
        ('RIGHTPADDING', (1,0), (1,0), 0),
    ]))
    story.append(sponsor_table)
    story.append(Spacer(1, 0.2 * inch))


    # --- Note and Smart Gates (Aligned with two columns) ---
    note_data = [
        [Paragraph("Note: The United Arab Emirates welcomes you and wishes you a happy stay. Please be sure to change your status or leave before the visa expires, so we can welcome you again", styles['NormalSmall']),
         Paragraph("تنبيه ترحب بك دولة الامارات العربية العربية المتحدة و تتمني لك إقامة سعيدة و يرجي التأكد من تعديل الوضع او المغادرة قبل انتهاء فترة صلاحية التأشيرة لنتمكن من الترحيب بك مرة اخرى", styles['ArabicText'])],
        [Paragraph("Enjoy Using Smart Gates across Dubai airports", styles['NormalSmall']),
         Paragraph("يمكنك التمتع بإستخدام البوابات الذكية عبر مطارات دبي", styles['ArabicText'])],
    ]
    note_table = Table(note_data, colWidths=[3.5*inch, 3.5*inch]) # Adjusted widths
    note_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (0,0), (0,0), 'LEFT'),
        ('ALIGN', (1,0), (1,0), 'RIGHT'),
        ('LEFTPADDING', (0,0), (0,0), 0),
        ('RIGHTPADDING', (1,0), (1,0), 0),
    ]))
    story.append(note_table)
    story.append(Spacer(1, 0.2 * inch))


    # --- Footer Details (Mixed alignment) ---
    # This section is complex due to mixed alignment and images.
    # We'll use a main table to structure it.
    footer_main_data = []

    # Row 1: SMART GATE DXB and dates
    footer_main_data.append([
        Paragraph("SMART GATE DXB", styles['h2']),
        Paragraph("18-06-2025 Dubai", styles['NormalSmall']),
        Paragraph("2025-08-16", styles['NormalSmall']),
        Paragraph("إذن دخول رقم", styles['ArabicText']),
        Paragraph("تاريخ ومحل الاصدار:", styles['ArabicText']),
        Paragraph("تاريخ صلاحية الدخول", styles['ArabicText']),
    ])

    # Row 2: U.I.D. No and related Arabic
    footer_main_data.append([
        Paragraph("U.I.D. No: 85835186", styles['NormalSmall']),
        "", # Empty cell for alignment
        "", # Empty cell for alignment
        Paragraph("الرقم الموحد", styles['ArabicText']),
        Paragraph("أجيز بدخول دولة الامارات العربية المتحدة الى:", styles['ArabicText']),
        "", # Empty cell for alignment
    ])

    # Row 3: Director General and contact info
    footer_main_data.append([
        Paragraph("Director General of Residency & Foreigners Affairs", styles['NormalSmall']),
        Paragraph("لتتواصل مع الإدارة يرجي الإتصال بخدمة أمر", styles['ArabicText']),
        Paragraph("For any inquiry please call AMER SERVICE", styles['NormalSmall']),
        Paragraph("tel: 04-3139999/8005111", styles['NormalSmall']),
        Paragraph("استوفيت الرسوم", styles['ArabicText']),
        Paragraph("كن أمنا في مجتمعك تعامل مع الأمين خدمة امر", styles['ArabicText']),
    ])

    # Row 4: Al Ameen section
    footer_main_data.append([
        Paragraph("A safer neighbourhood is a safer home.", styles['NormalSmall']),
        Paragraph("Toll free 8004888. www.alameen.ae", styles['NormalSmall']),
        Paragraph("الإدارة العامة للإقامة وشؤون الأجانب", styles['ArabicText']),
        Paragraph("الأمين", styles['ArabicText']),
        Paragraph("تكاتف مجتمعي - أمن مستدام", styles['ArabicText']),
        Paragraph("Community Solowym Security", styles['NormalSmall']),
        Paragraph("004", styles['NormalSmall']),
        Paragraph("AL AMEEN", styles['NormalSmall']),
    ])

    # This is a simplified table for the footer. A more exact replica would require nested tables
    # or direct canvas drawing for complex multi-column, multi-row, and image placements.
    footer_table = Table(footer_main_data, colWidths=[1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch]) # Example widths
    footer_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (0,0), (2,-1), 'LEFT'), # English text left-aligned
        ('ALIGN', (3,0), (-1,-1), 'RIGHT'), # Arabic text right-aligned
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(footer_table)
    story.append(Spacer(1, 0.2 * inch)) # Final spacer

    doc.build(story)
    print(f"PDF '{output_filename}' generated successfully.")

# --- Call the function to generate the PDF ---
generate_visa_pdf()
