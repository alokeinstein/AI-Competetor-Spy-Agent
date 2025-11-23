import re
from collections import Counter
from string import punctuation

# TEACHING: A simple non-LLM keyword extractor.
# Sometimes simple statistics are better than AI.
# We count word frequencies, ignoring common "stop words".

STOP_WORDS = set([
    "the", "and", "to", "of", "a", "in", "is", "that", "for", "it", "on", "with", "as", 
    "are", "this", "by", "at", "be", "or", "from", "an", "your", "we", "our", "can"
])

class KeywordExtractor:
    def extract(self, text: str, top_n: int = 10) -> list:
        """
        Extracts top N keywords from text.
        """
        # Lowercase and remove punctuation
        text = text.lower()
        text = re.sub(f"[{re.escape(punctuation)}]", "", text)
        
        words = text.split()
        
        # Filter stop words and short words
        filtered_words = [
            word for word in words 
            if word not in STOP_WORDS and len(word) > 3
        ]
        
        # Count frequency
        counter = Counter(filtered_words)
        
        # Return top N
        return [word for word, count in counter.most_common(top_n)]
