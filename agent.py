"""
Governance Drafting Agent (GDA)
Generates official government documents with proper formatting
"""

import os
from openai import OpenAI
from dotenv import load_dotenv
import json
from datetime import datetime

# Load environment variables
load_dotenv()

class GovernanceDraftingAgent:
    """Agent for generating official government drafts."""
    
    # Document templates and formats
    DOCUMENT_TYPES = {
        'note': 'Office Note',
        'letter': 'Official Letter',
        'order': 'Office Order',
        'gr': 'Government Resolution (GR)',
        'circular': 'Circular',
        'mom': 'Minutes of Meeting (MoM)'
    }
    
    def __init__(self):
        """Initialize the GDA with OpenAI client."""
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        self.client = OpenAI(api_key=api_key)
        self.model = os.getenv('OPENAI_MODEL', 'gpt-4')
        self.temperature = float(os.getenv('TEMPERATURE', '0.2'))
        
    def generate_draft(self, document_type, language, input_data, department=None, subject=None):
        """
        Generate official government draft.
        
        Args:
            document_type: Type of document (note/letter/order/gr/circular/mom)
            language: Output language (en/or/bilingual)
            input_data: Summary or points to include
            department: Government department name
            subject: Subject line (optional)
            
        Returns:
            dict with 'draft' and 'metadata'
        """
        
        # Validate document type
        if document_type not in self.DOCUMENT_TYPES:
            raise ValueError(f"Invalid document type. Must be one of: {', '.join(self.DOCUMENT_TYPES.keys())}")
        
        # Build the system prompt
        system_prompt = self._build_system_prompt(document_type, language)
        
        # Build the user prompt
        user_prompt = self._build_user_prompt(
            document_type, 
            input_data, 
            department, 
            subject, 
            language
        )
        
        # Generate draft using OpenAI
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                temperature=self.temperature,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ]
            )
            
            draft = response.choices[0].message.content
            
            # Extract metadata
            metadata = {
                'document_type': self.DOCUMENT_TYPES[document_type],
                'language': self._get_language_name(language),
                'generated_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'department': department or '[DEPARTMENT NAME REQUIRED]',
                'subject': subject or '[SUBJECT REQUIRED]'
            }
            
            return {
                'draft': draft,
                'metadata': metadata,
                'status': 'success'
            }
            
        except Exception as e:
            return {
                'draft': None,
                'metadata': None,
                'status': 'error',
                'error': str(e)
            }
    
    def _build_system_prompt(self, document_type, language):
        """Build system prompt based on document type and language."""
        
        base_prompt = f"""You are the Governance Drafting Agent (GDA), an expert in creating official government documents for Odisha Government.

Your task is to generate a {self.DOCUMENT_TYPES[document_type]}.

CRITICAL RULES:
1. Follow official government writing style and format for {self.DOCUMENT_TYPES[document_type]}
2. Use ONLY the information provided by the user
3. DO NOT add any new facts, assumptions, or details
4. If any required information is missing, write [DETAIL REQUIRED] or [SPECIFY DETAIL]
5. Use proper government document structure and formatting
6. Maintain formal, official tone throughout
7. Include proper headers, numbering, and sections as per government standards
8. Use correct salutations, closings, and signature blocks
"""
        
        # Language-specific instructions
        if language == 'en':
            base_prompt += "\n9. Output ONLY in English"
        elif language == 'or':
            base_prompt += "\n9. Output ONLY in Odia (ଓଡ଼ିଆ)"
        elif language == 'bilingual':
            base_prompt += "\n9. Output in BOTH English and Odia (ଓଡ଼ିଆ) - provide complete document in both languages"
        
        # Document-specific formatting guidelines
        format_guidelines = {
            'note': """
FORMAT GUIDELINES FOR OFFICE NOTE:
- Start with: "NOTE"
- Include: File Number, Date, Subject
- Use numbered paragraphs (1., 2., 3.)
- End with: Submitted for [approval/information/orders]
- Signature block: Name, Designation, Department
""",
            'letter': """
FORMAT GUIDELINES FOR OFFICIAL LETTER:
- Letter head section (Department name)
- Letter Number and Date (top right)
- To: [Addressee with designation]
- Subject: [Brief subject line]
- Sir/Madam,
- Body in paragraphs (numbered if multiple points)
- Closing: Yours faithfully/sincerely,
- Signature block: Name, Designation, Department
- Copy to: [If applicable]
""",
            'order': """
FORMAT GUIDELINES FOR OFFICE ORDER:
- Title: "OFFICE ORDER" / "ORDER"
- Order Number and Date
- Subject line
- Opening: "In exercise of the powers..."
- Ordered paragraphs (numbered: 1., 2., 3.)
- Effective date
- Signature: By Order, Name, Designation
""",
            'gr': """
FORMAT GUIDELINES FOR GOVERNMENT RESOLUTION:
- Title: "GOVERNMENT RESOLUTION" / "GR"
- Resolution Number and Date
- Department name
- Subject in bold or underlined
- "RESOLVED" paragraph
- Detailed provisions in numbered sections
- Reference to previous orders/acts if any
- Signature: By Order of the Governor, Secretary, Department
""",
            'circular': """
FORMAT GUIDELINES FOR CIRCULAR:
- Title: "CIRCULAR"
- Circular Number and Date
- To: All concerned [departments/offices]
- Subject line
- Body with clear instructions/guidelines
- Numbered points for multiple items
- Effective from: [date]
- Signature: Name, Designation, Department
""",
            'mom': """
FORMAT GUIDELINES FOR MINUTES OF MEETING:
- Title: "MINUTES OF MEETING"
- Meeting date, time, venue
- Attendees list (with designations)
- Agenda items
- Discussion points (numbered)
- Decisions taken (ACTION: who, what, when)
- Next meeting date (if scheduled)
- Prepared by: Name, Designation
- Approved by: Chairperson name
"""
        }
        
        base_prompt += format_guidelines.get(document_type, '')
        
        return base_prompt
    
    def _build_user_prompt(self, document_type, input_data, department, subject, language):
        """Build user prompt with the input data."""
        
        prompt = f"Generate a {self.DOCUMENT_TYPES[document_type]} with the following details:\n\n"
        
        if department:
            prompt += f"DEPARTMENT: {department}\n"
        
        if subject:
            prompt += f"SUBJECT: {subject}\n"
        
        prompt += f"\nCONTENT TO INCLUDE:\n{input_data}\n"
        
        prompt += f"\nLANGUAGE: {self._get_language_name(language)}\n"
        
        prompt += "\nGenerate the complete draft following all formatting guidelines and using ONLY the information provided above."
        
        return prompt
    
    def _get_language_name(self, code):
        """Convert language code to name."""
        mapping = {
            'en': 'English',
            'or': 'Odia (ଓଡ଼ିଆ)',
            'bilingual': 'English + Odia (Bilingual)'
        }
        return mapping.get(code, 'English')
    
    def list_document_types(self):
        """Return available document types."""
        return self.DOCUMENT_TYPES


# CLI for testing
if __name__ == "__main__":
    agent = GovernanceDraftingAgent()
    
    print("🏛️  Governance Drafting Agent - Test")
    print("=" * 60)
    
    # Test with a sample office note
    input_data = """
    - Request for approval to procure 50 laptops for the department
    - Estimated cost: Rs. 35,00,000
    - Purpose: Digital literacy training program
    - Timeline: Procurement to be completed by March 2025
    - Vendor: To be selected through tender process
    """
    
    result = agent.generate_draft(
        document_type='note',
        language='en',
        input_data=input_data,
        department='Department of Information Technology',
        subject='Purchase of Laptops for Digital Literacy Program'
    )
    
    if result['status'] == 'success':
        print("\n✅ Draft Generated Successfully\n")
        print(result['draft'])
        print("\n" + "=" * 60)
        print("Metadata:", json.dumps(result['metadata'], indent=2))
    else:
        print(f"\n❌ Error: {result['error']}")
