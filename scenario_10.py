#Scenario 10: Summarization with Constraints
#Task: Write a prompt to summarize a news article into 2 sentences. If the summary exceeds 50 words, truncate it to the nearest complete sentence.

import re

def enforce_constraints(summary_text):
    
    sentences = re.split(r'(?<=[.!?]) +', summary_text.strip())
    
    truncated = sentences[:2]
    
    final_summary = " ".join(truncated)
    
    words = final_summary.split()
    
    if len(words) > 50:
        final_summary = " ".join(words[:50])
        
        if not final_summary.endswith(('.', '!', '?')):
            final_summary += "..."
    
    return final_summary