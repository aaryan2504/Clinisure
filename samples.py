"""
Pre-loaded clinical report benchmark dataset for CliniSure.
Spans 7 authentic diagnostic domains across clinical medicine:
1. Hematology (Complete Blood Count / Anemia)
2. Biochemistry (Lipid Profile & Metabolic Panel / Cardiovascular & Prediabetes)
3. Neuroradiology (Brain MRI / Ischemic Changes & Stroke Rule-out)
4. Pulmonology (Chest X-Ray / Radiography)
5. Endocrinology (Thyroid Function Panel / Hashimoto's Hypothyroidism)
6. Cardiology (12-Lead ECG & Echocardiogram / LVH & Preserved EF)
7. Gastroenterology (Liver Function & Abdominal Ultrasound / Hepatic Steatosis)
"""

SAMPLE_REPORTS = {
    "Complete Blood Count (CBC)": {
        "type": "Hematology / Blood Test",
        "patient_context": "42-year-old female presenting with fatigue and mild pallor.",
        "text": """CLINICAL LABORATORY REPORT: COMPLETE BLOOD COUNT (CBC) WITH DIFFERENTIAL
PATIENT ID: MED-88201
REFERRING PHYSICIAN: Dr. S. K. Sharma, MD (Internal Medicine)

TEST NAME                       OBSERVED VALUE       REFERENCE INTERVAL     STATUS
----------------------------------------------------------------------------------
Hemoglobin (Hb)                 10.1 g/dL            12.0 - 15.5 g/dL       LOW
Hematocrit (Hct)                31.2 %               37.0 - 48.0 %          LOW
RBC Count                       3.80 x10^12/L        4.20 - 5.40 x10^12/L   LOW
Mean Corpuscular Volume (MCV)   72.4 fL              80.0 - 100.0 fL        LOW (Microcytic)
Mean Corpuscular Hb (MCH)       23.1 pg              27.0 - 33.0 pg         LOW (Hypochromic)
Red Cell Distrib Width (RDW)    16.8 %               11.5 - 14.5 %          ELEVATED
White Blood Cell Count (WBC)    6.2 x10^9/L          4.5 - 11.0 x10^9/L     NORMAL
Platelet Count                  285 x10^9/L          150 - 450 x10^9/L      NORMAL

PERIPHERAL BLOOD SMEAR:
Anisopoikilocytosis noted with predominant microcytosis and hypochromia. No schistocytes, blasts, or dysplastic forms identified. Platelet morphology unremarkable.

IMPRESSION:
Microcytic hypochromic anemia morphology, consistent with iron-deficiency anemia or mild hemoglobinopathy. Serum ferritin and iron studies correlation recommended.
"""
    },
    
    "Lipid Profile & Metabolic Panel": {
        "type": "Biochemistry / Cardiovascular Risk",
        "patient_context": "55-year-old male, routine annual health checkup.",
        "text": """CLINICAL BIOCHEMISTRY REPORT: LIPID PROFILE & FASTING METABOLIC PANEL
PATIENT ID: MED-40912
SPECIMEN: Fasting Serum (12-hour fast confirmed)

TEST NAME                       OBSERVED VALUE       REFERENCE RANGE        STATUS
----------------------------------------------------------------------------------
Fasting Blood Glucose           118 mg/dL            70 - 99 mg/dL          ELEVATED (Impaired)
Glycated Hemoglobin (HbA1c)     6.1 %                < 5.7 %                PRE-DIABETIC RANGE
Total Cholesterol               248 mg/dL            < 200 mg/dL            ELEVATED
Triglycerides                   210 mg/dL            < 150 mg/dL            ELEVATED
HDL Cholesterol ('Good')        38 mg/dL             > 40 mg/dL             LOW
LDL Cholesterol ('Bad')         168 mg/dL            < 100 mg/dL            ELEVATED
VLDL Cholesterol                42 mg/dL             < 30 mg/dL             ELEVATED
Serum Creatinine                0.95 mg/dL           0.70 - 1.20 mg/dL      NORMAL
Estimated GFR (CKD-EPI)         88 mL/min/1.73m2     > 60 mL/min/1.73m2     NORMAL
Alanine Aminotransferase (ALT)  48 U/L               < 41 U/L               MILD ELEVATION

CLINICAL IMPRESSION:
1. Mixed dyslipidemia characterized by elevated atherogenic fractions (LDL-C, non-HDL-C) and hypertriglyceridemia.
2. Impaired fasting glycemia with prediabetic HbA1c threshold.
3. Mild transaminitis, potentially secondary to hepatic steatosis (fatty liver). Cardiovascular risk optimization and dietary consultation indicated.
"""
    },

    "Brain MRI Radiology Report": {
        "type": "Neuroradiology / Imaging",
        "patient_context": "68-year-old patient evaluated for intermittent tension-type headaches.",
        "text": """DEPARTMENT OF RADIOLOGY: MAGNETIC RESONANCE IMAGING (MRI) - BRAIN
EXAM DATE: October 2026
TECHNIQUE: Multiplanar multi-echo T1, T2, FLAIR, and DWI sequences acquired without intravenous gadolinium contrast.

FINDINGS:
There is no evidence of acute territorial cortical infarction or restricted diffusion on DWI sequences.
No evidence of acute intracranial hemorrhage, mass effect, midline shift, or hydrocephalus.
T2 and FLAIR hyperintensities are demonstrated in the deep periventricular white matter and centrum semiovale bilaterally, non-confluent, Fazekas Grade 1.
The basal ganglia, thalamus, and posterior fossa structures demonstrate normal signal characteristics.
The craniocervical junction is intact. Sella turcica and orbital contents are unremarkable.
Mild paranasal ethmoid mucosal thickening noted.

IMPRESSION:
1. No acute intracranial territorial infarction, hemorrhage, or mass lesion.
2. Mild chronic bilateral periventricular microvascular ischemic changes (Fazekas Grade 1), common with age-related microangiopathy and vascular risk factors.
3. Incidental mild ethmoid sinus mucosal disease.
"""
    },

    "Chest X-Ray / Radiography": {
        "type": "Pulmonology / Thoracic Imaging",
        "patient_context": "52-year-old male with persistent dry cough and mild exertional dyspnea.",
        "text": """DEPARTMENT OF RADIOLOGY: CHEST RADIOGRAPH (POSTEROANTERIOR & LATERAL VIEWS)
EXAM DATE: October 2026
CLINICAL INDICATION: Cough and exertional shortness of breath; rule out pneumonia.

FINDINGS:
The lungs demonstrate clear apical and mid-zones.
Mild dependent bibasilar subsegmental atelectasis is noted at the lung bases, without focal confluent consolidation.
No pneumothorax, large pleural effusion, or acute pulmonary edema identified.
The cardiothoracic ratio is 0.48, which is within physiologic normal limits (< 0.50).
The cardiac silhouette, aortic knob, and mediastinal contours are unremarkable.
Hilar vascular structures are within normal caliber.
The visualised osseous structures of the bony thorax demonstrate mild degenerative osteophytosis of the thoracic spine, unremarkable for age.
Costophrenic and cardiophrenic angles are well delineated.

IMPRESSION:
1. No acute focal pneumonia, pneumothorax, or large pleural effusion.
2. Mild bibasilar subsegmental atelectasis, commonly seen with shallow breathing or hypoventilation.
3. Clinically correlate; follow-up chest radiograph recommended if symptoms persist.
"""
    },

    "Thyroid Function Panel (TFT)": {
        "type": "Endocrinology / Hormonal Panel",
        "patient_context": "38-year-old female presenting with chronic fatigue, unexplained weight gain, and cold intolerance.",
        "text": """CLINICAL ENDOCRINOLOGY REPORT: COMPREHENSIVE THYROID FUNCTION PANEL
SPECIMEN: Serum
REFERRING PHYSICIAN: Dr. R. K. Mehta, MD (Endocrinology)

TEST NAME                       OBSERVED VALUE       REFERENCE RANGE        STATUS
----------------------------------------------------------------------------------
Thyroid Stimulating Hormone     8.45 uIU/mL          0.45 - 4.50 uIU/mL     ELEVATED
Free Thyroxine (FT4)            0.76 ng/dL           0.82 - 1.77 ng/dL      LOW
Free Triiodothyronine (FT3)     2.4 pg/mL            2.0 - 4.4 pg/mL        NORMAL
Thyroid Peroxidase Ab (TPO)     146 IU/mL            < 35 IU/mL             ELEVATED (Positive)
Thyroglobulin Antibodies        18 IU/mL             < 20 IU/mL             NORMAL

CLINICAL IMPRESSION:
1. Primary overt-to-subclinical hypothyroidism characterized by elevated TSH and subnormal Free T4.
2. High titer of Anti-TPO antibodies confirms Hashimoto's autoimmune thyroiditis as the underlying etiology.
3. Clinical evaluation for levothyroxine sodium hormone replacement therapy is indicated.
"""
    },

    "12-Lead ECG & Echocardiogram": {
        "type": "Cardiology / Cardiovascular Diagnostics",
        "patient_context": "61-year-old male with long-standing hypertension evaluated for baseline cardiovascular risk.",
        "text": """CARDIOLOGY DIAGNOSTIC REPORT: 12-LEAD ECG & TRANSTHORACIC ECHOCARDIOGRAM
EXAM DATE: October 2026

12-LEAD ELECTROCARDIOGRAM (ECG):
Rhythm: Normal sinus rhythm. Heart rate: 74 bpm.
PR Interval: 156 ms (Normal: 120-200 ms). QRS Duration: 92 ms (Normal: < 120 ms). QTc Interval: 422 ms.
Axis: Normal axis (35 degrees).
Findings: Voltage criteria for left ventricular hypertrophy (Sokolow-Lyon index > 35 mm). Non-specific minor ST-segment depression and T-wave flattening in lateral leads (I, aVL, V5, V6). No acute ischemic ST-elevation.

TRANSTHORACIC ECHOCARDIOGRAM (TTE):
1. Left Ventricular Systolic Function: Preserved. Calculated Left Ventricular Ejection Fraction (LVEF): 58-60%.
2. Left Ventricle: Concentric left ventricular hypertrophy with interventricular septal thickness of 12.5 mm (Normal: 6-10 mm).
3. Diastolic Function: Grade 1 diastolic dysfunction (impaired relaxation pattern with mitral E/A ratio < 0.8).
4. Regional Wall Motion: No regional wall motion abnormalities (RWMA) identified at rest.
5. Valvular Structure: Mild aortic valve sclerosis without hemodynamically significant stenosis. Trace mitral regurgitation.

IMPRESSION:
1. Preserved left ventricular ejection fraction (58-60%) with no acute resting wall motion abnormalities.
2. Concentric left ventricular hypertrophy and Grade 1 diastolic dysfunction, consistent with chronic hypertensive heart disease.
3. Blood pressure optimization and lifestyle cardiovascular risk factor reduction recommended.
"""
    },

    "Liver Function & Ultrasound": {
        "type": "Gastroenterology / Hepatology",
        "patient_context": "47-year-old male evaluated for elevated liver enzymes on routine health check.",
        "text": """GASTROENTEROLOGY & HEPATOBILIARY REPORT: LIVER ENZYMES & ABDOMINAL ULTRASOUND
SPECIMEN: Fasting Serum & Real-time Sonography

LIVER FUNCTION TESTS:
TEST NAME                       OBSERVED VALUE       REFERENCE RANGE        STATUS
----------------------------------------------------------------------------------
Total Bilirubin                 0.85 mg/dL           0.20 - 1.20 mg/dL      NORMAL
Direct (Conjugated) Bilirubin   0.22 mg/dL           0.00 - 0.30 mg/dL      NORMAL
Alanine Aminotransferase (ALT)  68 U/L               < 45 U/L               ELEVATED
Aspartate Aminotransferase(AST) 52 U/L               < 40 U/L               ELEVATED
Alkaline Phosphatase (ALP)      78 U/L               40 - 130 U/L           NORMAL
Gamma-Glutamyl Transferase(GGT) 58 U/L               < 55 U/L               MILD ELEVATION
Total Serum Protein             7.4 g/dL             6.3 - 8.3 g/dL         NORMAL
Serum Albumin                   4.3 g/dL             3.5 - 5.0 g/dL         NORMAL

ABDOMINAL ULTRASOUND (USG):
Liver: Normal in size (span 14.8 cm). Diffuse, homogeneous increase in fine parenchymal echogenicity with mild posterior acoustic attenuation. Vascular architecture preserved. No focal hepatic mass or cyst.
Gallbladder & Biliary Tree: Gallbladder is well distended with thin walls. No cholelithiasis (gallstones), sludge, or wall thickening. Common bile duct is non-dilated (caliber 3.8 mm).
Spleen & Pancreas: Unremarkable.

IMPRESSION:
1. Mild transaminitis (ALT > AST) and sonographic findings consistent with Grade 1 diffuse hepatic steatosis (Metabolic Dysfunction-Associated Steatotic Liver Disease / Non-Alcoholic Fatty Liver).
2. No sonographic evidence of biliary ductal dilation, cirrhosis, or cholelithiasis.
3. Lifestyle modification, metabolic risk optimization (weight, lipids, glycemic control), and repeat LFTs in 3 months recommended.
"""
    }
}
