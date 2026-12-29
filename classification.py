"""Transparent evidence extraction; NOT speaker attribution or semantic AI."""
import re

RULES = {
 'contact': {'patterns': [r'\b(?:your|the) name\b', r'\b(?:mobile|phone|contact) number\b', r'\b(?:email address|your email|email id)\b'], 'labels': ['Name', 'Mobile Number', 'Email Address']},
 'finance': {'patterns': [r'\bfinanc(?:e|ing)\b', r'\binstallments?\b', r'\bloan\b', r'\bpayment plan\b', r'\bcredit\b'], 'labels': []},
 'warranty': {'patterns': [r'\bwarranty\b', r'\bcva\b', r'customer value agreement', r'annual maintenance', r'\bamc\b'], 'labels': []},
 'quote': {'patterns': [r'\bquotation\b', r'\bquote\b', r'\bprice\b', r'\bestimat(?:e|ed)\b', r'\b(?:aed|omr|bhd|qar)\b'], 'labels': []},
 'job_site': {'patterns': [r'job site', r'project location', r'site location', r'\bapplication\b', r'construction project'], 'labels': []},
 'company': {'patterns': [r'company name', r'your company', r'which company', r'\bindustry\b', r'business activity', r'where are you located'], 'labels': []},
}

def classify(question: str, transcript: str) -> dict:
    q = question.lower()
    if 'contact details' in q: category = 'contact'
    elif 'finance' in q: category = 'finance'
    elif any(t in q for t in ('warranty', 'maintenance contract', 'additional services', 'cva')): category = 'warranty'
    elif any(t in q for t in ('quote', 'price')): category = 'quote'
    elif 'job site' in q or 'application' in q: category = 'job_site'
    elif 'company' in q or 'business' in q: category = 'company'
    else: return {'category': 'unmapped', 'evidence': '', 'indicators': [], 'proposed_rating': None}
    spec = RULES[category]
    sentences = [s.strip() for s in re.split(r'[.!?\n]+', transcript) if s.strip()]
    matched = [s for s in sentences if any(re.search(p, s, re.I) for p in spec['patterns'])]
    indicators = [label for p, label in zip(spec['patterns'], spec['labels']) if re.search(p, transcript, re.I)]
    # Only contact-detail indicator count maps to the original 0-3 rubric.
    # Even here, it is a candidate score, not a verified salesperson action.
    proposed = min(3, len(indicators)) if category == 'contact' and matched else None
    return {'category': category, 'evidence': ' | '.join(matched[:3]), 'indicators': indicators, 'proposed_rating': proposed}
