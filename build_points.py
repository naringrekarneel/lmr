"""Generate structured revision_points.json for the standalone ISR Revision Points website."""

from __future__ import annotations

import json
from pathlib import Path

OUT_PATH = Path(__file__).resolve().parent / "data" / "revision_points.json"

UNITS = [
    {
        "id": "unit-1",
        "roman": "Unit I",
        "title": "Introduction to Information Retrieval",
        "accent": "#38bdf8",
        "topics": [
            {
                "num": "01",
                "title": "IR System Architecture & Pipeline",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Document Side (Offline)",
                        "steps": [
                            "Document Collection",
                            "Document Processing (Tokenization, Stop-Word Removal, Stemming / Lemma)",
                            "Index Construction / Indexing",
                            "Inverted Index",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Query Side (Online)",
                        "steps": [
                            "User Query",
                            "Query Processing (Tokenization, Normalization)",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Retrieval & Output",
                        "steps": [
                            "Matching / Retrieval Model",
                            "Ranking of Documents",
                            "Search Results / Retrieved Docs",
                        ],
                    },
                ],
            },
            {
                "num": "02",
                "title": "Information Retrieval (IR) vs. Data Retrieval",
                "blocks": [
                    {
                        "kind": "table",
                        "label": "Key Differences (10 Basis Points)",
                        "headers": ["Basis", "Information Retrieval (IR)", "Data Retrieval (DR)"],
                        "rows": [
                            ["Meaning", "Relevant info / documents", "Exact data / DB / structured storage"],
                            ["Data Type", "Unstructured / semi-structured", "Structured data"],
                            ["Query", "Natural language", "Formal queries (SQL)"],
                            ["Matching", "Relevance / similarity / keywords / meaning", "Exact conditions / values"],
                            ["Result", "Partially relevant documents", "Exact matching records"],
                            ["Ranking", "Ranked by relevance", "Not ranked by relevance"],
                            ["Precision", "Exact match not required", "Exact match usually required"],
                            ["Examples", "Google Search / search engines", "SQL (MySQL / Oracle / PostgreSQL)"],
                            ["Main Objective", "Most relevant information", "Required data / records"],
                            ["Evaluation", "Precision / Recall / F1-score", "Correctness / Execution time / Completeness"],
                        ],
                    }
                ],
            },
            {
                "num": "03",
                "title": "Text Pre-Processing in IR",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Pipeline Process",
                        "steps": [
                            "Raw Text",
                            "Tokenization (Individual words / tokens)",
                            "Stop-Word Removal (Remove common words)",
                            "Stemming / Lemmatization (Base / normalized words)",
                            "Processed Text",
                            "Information Retrieval",
                        ],
                    }
                ],
            },
            {
                "num": "04",
                "title": "TF-IDF Weighting with Formula",
                "blocks": [
                    {
                        "kind": "formulas",
                        "label": "Core Formulas",
                        "items": [
                            {
                                "name": "TF(t, d)",
                                "tex": r"\text{TF}(t, d) = \frac{\text{Number of times term } t \text{ appears in } d}{\text{Total terms in } d}",
                            },
                            {
                                "name": "IDF(t)",
                                "tex": r"\text{IDF}(t) = \log\!\left(\frac{N}{\text{df}(t)}\right)",
                            },
                            {
                                "name": "TF-IDF(t, d)",
                                "tex": r"\text{TF-IDF}(t, d) = \text{TF}(t, d) \times \text{IDF}(t)",
                            },
                        ],
                    }
                ],
            },
            {
                "num": "05",
                "title": "Similarity Measures & Document Clustering",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Similarity Measures",
                        "items": [
                            "Cosine Similarity",
                            "Jaccard Similarity",
                            "Dice Similarity",
                            "Euclidean Distance",
                            "Manhattan Distance",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Document Clustering Process",
                        "steps": [
                            "Document Collection",
                            "Text Pre-Processing",
                            "Document Representation (TF-IDF / Embeddings)",
                            "Similarity Measure",
                            "Clustering Algorithm",
                            "Document Clusters",
                            "Search / Organization / Recommendation",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Clustering Algorithms",
                        "items": ["K-Means", "Hierarchical", "DBSCAN"],
                    },
                    {
                        "kind": "tags",
                        "label": "Applications",
                        "items": [
                            "Search result organization",
                            "Document organization",
                            "Article classification",
                            "Query clustering",
                            "Duplicate detection",
                            "Recommendation systems",
                        ],
                    },
                ],
            },
            {
                "num": "06",
                "title": "Neural Text Representation & Word Embeddings",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Word Embeddings Pipeline",
                        "steps": [
                            "Large Text Corpus",
                            "Text Pre-Processing",
                            "Neural Embedding Model (Word2Vec / GloVe / FastText)",
                            "Dense Word Vectors",
                            "Similarity / Classification",
                            "NLP / IR Applications",
                        ],
                    },
                    {
                        "kind": "table",
                        "label": "Word2Vec vs. GloVe vs. FastText",
                        "headers": ["Feature", "Word2Vec", "GloVe", "FastText"],
                        "rows": [
                            ["Main Idea", "Predict local context / target", "Global co-occurrence factorization", "Subword character n-gram vectors"],
                            ["Approach", "Predictive (shallow NN)", "Count-based matrix factorization", "Predictive + subword decomposition"],
                            ["Context", "Local sliding window", "Global corpus word-word counts", "Local window + internal subwords"],
                            ["Handles Rare Words", "Moderate (Skip-gram helps)", "Good via global counts", "Strong (shares subwords)"],
                            ["OOV Words", "Cannot handle unseen words", "Cannot handle unseen words", "Handles OOV via char n-grams"],
                            ["Morphology", "Ignored (whole word unit)", "Ignored (whole word unit)", "Captured via prefixes/suffixes"],
                            ["Main Architectures", "CBOW & Skip-Gram", "Weighted log-bilinear regression", "CBOW / Skip-Gram + n-grams"],
                            ["Typical Strength", "Fast semantic analogies", "Captures global statistics", "Morphology, typos & rare/OOV terms"],
                        ],
                    },
                ],
            },
            {
                "num": "07",
                "title": "Semantic Similarity in IR",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Methods",
                        "items": [
                            "Word embeddings (Word2Vec, GloVe, FastText)",
                            "Sentence and document embeddings",
                            "Transformer-based models",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Importance",
                        "items": [
                            "Improves search relevance",
                            "Handles synonyms",
                            "Handles different word forms",
                            "Improves query expansion",
                            "Handles natural-language queries",
                            "Improves question answering",
                            "Helps document clustering",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Semantic Similarity Process",
                        "steps": [
                            "User Query",
                            "Query Embedding",
                            "Compare with Document Vectors",
                            "Similarity Score",
                            "Rank Results",
                            "Relevant Documents",
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "unit-2",
        "roman": "Unit II",
        "title": "Indexing, Compression & Hashing",
        "accent": "#34d399",
        "topics": [
            {
                "num": "01",
                "title": "Inverted Index",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Process",
                        "steps": [
                            "Document Collection",
                            "Text Processing (Tokenization, Case Folding, Stop-Word Removal, Stemming / Lemmatization)",
                            "Term Identification",
                            "Create Postings Lists",
                            "Query Processing",
                        ],
                    },
                    {
                        "kind": "pros",
                        "label": "Pros",
                        "items": [
                            "Fast searching",
                            "Efficient Boolean queries (AND / OR / NOT)",
                            "Scalable",
                            "Supports ranking (TF-IDF)",
                            "Supports phrase searching",
                            "Reduces search time",
                        ],
                    },
                    {
                        "kind": "cons",
                        "label": "Cons",
                        "items": [
                            "Storage requirement",
                            "Index construction cost",
                            "Updating the index",
                            "Preprocessing dependency",
                            "Complex implementation",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Applications",
                        "items": [
                            "Search engines",
                            "Digital libraries",
                            "Document retrieval systems",
                            "E-commerce search",
                            "Enterprise search systems",
                            "Database search systems",
                            "Text mining applications",
                        ],
                    },
                ],
            },
            {
                "num": "02",
                "title": "Positional Index",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Process",
                        "steps": [
                            "Tokenization",
                            "Assign Positions",
                            "Build the Index",
                            "Process the Query",
                        ],
                    },
                    {
                        "kind": "pros",
                        "label": "Pros",
                        "items": [
                            "Supports phrase queries",
                            "Supports proximity searches",
                            "Improves search accuracy",
                            "Useful for ranking",
                            "Supports advanced search operations (phrase matching, NEAR queries)",
                        ],
                    },
                    {
                        "kind": "cons",
                        "label": "Cons",
                        "items": [
                            "Requires more storage",
                            "Index construction is more complex",
                            "Updating the index requires additional processing",
                            "Searching requires processing positional information",
                        ],
                    },
                ],
            },
            {
                "num": "03",
                "title": "Index Compression",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Dictionary Compression",
                        "items": [
                            "String compression (shared prefix)",
                            "Front coding (sorted terms: shared prefix + differing suffixes)",
                        ],
                    },
                    {
                        "kind": "formulas",
                        "label": "Postings List Compression — Gap Encoding",
                        "items": [
                            {
                                "name": "d-Gap Formula",
                                "tex": r"g_1 = d_1, \qquad g_i = d_i - d_{i-1}",
                            }
                        ],
                    },
                    {
                        "kind": "pros",
                        "label": "Variable-Byte (VB) Encoding (Variable bytes per integer)",
                        "items": [
                            "Simple to implement",
                            "Fast encoding and decoding",
                            "Good for postings lists",
                            "Reduces storage requirements",
                        ],
                    },
                    {
                        "kind": "pros",
                        "label": "Elias Gamma Encoding — Pros (Bit-level: length + binary offset)",
                        "items": [
                            "Good compression for small integers",
                            "Useful for gap-encoded postings",
                            "Better than fixed-length encoding",
                        ],
                    },
                    {
                        "kind": "cons",
                        "label": "Elias Gamma Encoding — Cons",
                        "items": [
                            "Higher encoding/decoding compute cost than VB",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Elias Delta Encoding",
                        "items": [
                            "Bit-level code encoding length using Gamma + binary offset (optimal for very large integers)",
                        ],
                    },
                    {
                        "kind": "pros",
                        "label": "Overall Compression Pros",
                        "items": [
                            "Reduces storage space",
                            "Improves memory utilization",
                            "Reduces disk I/O",
                            "Improves query processing speed",
                            "Allows larger indexes in memory",
                            "Makes large-scale search engines more efficient",
                        ],
                    },
                ],
            },
            {
                "num": "04",
                "title": "Hashing in Information Retrieval",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Roles",
                        "items": [
                            "Fast term lookup",
                            "Fast dictionary searching (search / insert / delete)",
                            "Faster index construction",
                            "Duplicate detection",
                            "Mapping terms to postings",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Collision Handling",
                        "items": [
                            "Separate chaining",
                            "Linear probing",
                            "Quadratic probing",
                        ],
                    },
                    {
                        "kind": "pros",
                        "label": "Pros",
                        "items": [
                            "Fast lookup (~O(1))",
                            "Fast insertion",
                            "Efficient dictionary management",
                            "Fast duplicate detection",
                            "Simple implementation",
                            "Useful during index construction",
                        ],
                    },
                    {
                        "kind": "cons",
                        "label": "Cons",
                        "items": [
                            "Collisions can occur",
                            "Poor hash function increases collisions",
                            "Additional memory required",
                            "Does not maintain sorted order",
                            "Resizing required",
                            "Less suitable for ordered traversal",
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "unit-3",
        "roman": "Unit III",
        "title": "Query Processing & Intelligent Search",
        "accent": "#a78bfa",
        "topics": [
            {
                "num": "01",
                "title": "Query Expansion",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Techniques",
                        "items": [
                            "Synonym-based",
                            "Thesaurus-based",
                            "Relevance feedback",
                            "Pseudo-relevance feedback",
                            "User search history",
                            "Ontology-based",
                            "Semantic expansion",
                        ],
                    },
                    {
                        "kind": "pros",
                        "label": "Pros",
                        "items": [
                            "Improves recall",
                            "Handles vocabulary mismatch",
                            "Improves search results",
                            "Helps ambiguous queries",
                            "Reduces user effort",
                            "Useful in specialized domains",
                        ],
                    },
                    {
                        "kind": "cons",
                        "label": "Cons",
                        "items": [
                            "Query drift",
                            "Reduced precision",
                            "Ambiguity",
                            "Computational cost",
                            "Requires knowledge resources",
                            "Incorrect expansion terms",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Process",
                        "steps": [
                            "User Query",
                            "Analyze Query Terms",
                            "Find Related Terms",
                            "Expanded Query",
                            "Search System",
                            "Retrieved Docs",
                        ],
                    },
                ],
            },
            {
                "num": "02",
                "title": "Relevance Feedback",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Types",
                        "items": ["Explicit", "Implicit", "Pseudo (Blind)"],
                    },
                    {
                        "kind": "flow",
                        "label": "Rocchio Working",
                        "steps": [
                            "Submit Query",
                            "Retrieve Docs",
                            "Collect Feedback",
                            "Calculate Relevant Doc Centroid",
                            "Calculate Non-Relevant Doc Centroid",
                            "Modify the Query",
                            "Perform Search Again",
                        ],
                    },
                    {
                        "kind": "pros",
                        "label": "Pros",
                        "items": [
                            "Improves precision & recall",
                            "Resolves vocabulary mismatch",
                            "Understands user intent",
                            "Reduces irrelevant results",
                            "Provides personalized search",
                        ],
                    },
                    {
                        "kind": "cons",
                        "label": "Cons",
                        "items": [
                            "Requires user feedback",
                            "Query drift risk",
                            "Not ideal for short queries",
                            "Assumes vector representation",
                            "Quality depends on feedback",
                        ],
                    },
                ],
            },
            {
                "num": "03",
                "title": "Query Optimization",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Techniques",
                        "items": [
                            "Query expansion",
                            "Stop-word removal",
                            "Stemming",
                            "Lemmatization",
                            "Spell correction",
                            "Relevance feedback",
                            "Query term weighting",
                            "Boolean query optimization",
                            "Phrase searching",
                            "Index optimization",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Working",
                        "steps": [
                            "Stop-Word Removal",
                            "Normalize Terms",
                            "Expand Terms",
                            "Apply Term Weighting",
                            "Search Inverted Index",
                            "Rank Results",
                        ],
                    },
                    {
                        "kind": "pros",
                        "label": "Pros",
                        "items": [
                            "Reduces search time",
                            "Reduces compute cost",
                            "Improves precision",
                            "Improves recall",
                            "Reduces irrelevant results",
                        ],
                    },
                ],
            },
            {
                "num": "04",
                "title": "Pattern Queries",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Types",
                        "items": [
                            "Wildcard queries",
                            "Regular Expression (RegEx) queries",
                            "Fuzzy queries",
                            "Structural queries",
                            "Keyword queries",
                        ],
                    }
                ],
            },
            {
                "num": "05",
                "title": "CLIR (Cross-Language Information Retrieval)",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Architecture",
                        "steps": [
                            "User Query",
                            "Query Processing",
                            "Language Identification",
                            "Query Translation",
                            "Target-Language Query",
                            "Search Index",
                            "Retrieve Docs",
                            "Rank Relevant Results",
                            "Result to User",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Techniques",
                        "items": [
                            "Machine translation",
                            "Dictionary-based translation",
                            "Multilingual ontology",
                            "Neural translation",
                        ],
                    },
                ],
            },
            {
                "num": "06",
                "title": "Conversational Search",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Characteristics",
                        "items": [
                            "Context awareness",
                            "Natural language interaction",
                            "Multi-turn interaction",
                            "Intent understanding",
                            "Clarification",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Working",
                        "steps": [
                            "User Query",
                            "Analyze Query",
                            "Use Conversation History",
                            "Reformulate Query",
                            "Retrieve Info",
                            "Generate Response",
                        ],
                    },
                ],
            },
            {
                "num": "07",
                "title": "Voice-Based Search",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Architecture",
                        "steps": [
                            "User Speech",
                            "Speech Capture",
                            "Speech-to-Text (ASR)",
                            "Query Processing",
                            "Information Retrieval",
                            "Ranking",
                            "Response Generation",
                            "User Response",
                        ],
                    }
                ],
            },
            {
                "num": "08",
                "title": "Question Answering (QA)",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Architecture",
                        "steps": [
                            "Question Input",
                            "Question Processing",
                            "Question Classification",
                            "Query Reformulation",
                            "Information Retrieval",
                            "Candidate Answer Extraction",
                            "Answer Ranking",
                            "Answer Generation",
                        ],
                    }
                ],
            },
        ],
    },
    {
        "id": "unit-4",
        "roman": "Unit IV",
        "title": "Evaluation, UX & Human-Centered Retrieval",
        "accent": "#818cf8",
        "topics": [
            {
                "num": "01",
                "title": "Search Interface & UX Design",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Components",
                        "items": [
                            "Search box",
                            "Search button",
                            "Suggestions",
                            "Filters",
                            "Sorting",
                            "Query refinement tool",
                            "Result preview",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Design Principles",
                        "items": [
                            "Simplicity",
                            "Clarity",
                            "Autocomplete",
                            "Spelling correction",
                            "Filters",
                            "Feedback",
                            "Transparency",
                            "Consistency",
                            "Accessibility",
                            "Responsive design",
                            "Error tolerance",
                        ],
                    },
                ],
            },
            {
                "num": "02",
                "title": "Behavioral Analytics & Signals",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Important Behavioral Signals",
                        "items": [
                            "Clicks",
                            "Dwell time",
                            "Query reformulation",
                            "Scrolling",
                            "Search abandonment",
                            "Repeated searches",
                            "Session duration",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "How It Improves Search",
                        "items": [
                            "Ranking improvement",
                            "Query understanding",
                            "Personalization",
                            "Query suggestions",
                            "Detecting poor search results",
                        ],
                    },
                ],
            },
            {
                "num": "03",
                "title": "Personalization & User Modeling",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Information Used for User Modeling",
                        "items": [
                            "Search history",
                            "Dwell time",
                            "User preferences",
                            "Context",
                            "Demographics",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Types of User Models",
                        "items": [
                            "Static user model",
                            "Dynamic user model",
                            "Short-term user model",
                            "Long-term user model",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "How Personalization Works",
                        "steps": [
                            "Collect User Information",
                            "Build User Model",
                            "Personalize Ranking",
                            "Present Personalized Results",
                        ],
                    },
                ],
            },
            {
                "num": "04",
                "title": "Trust and Transparency in Search Results",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Core Aspects",
                        "items": [
                            "Explainability in search",
                            "Source information",
                            "Ranking transparency",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Important Principles",
                        "items": [
                            "Source info",
                            "Explainability",
                            "Ranking transparency",
                            "Evidence",
                            "Clear uncertainty",
                        ],
                    },
                ],
            },
            {
                "num": "05",
                "title": "User-Centric Evaluation & Search UX",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Important User-Centric Factors",
                        "items": [
                            "User satisfaction",
                            "Task success",
                            "Search time",
                            "User effort",
                            "Click behaviour",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "User-Centric Evaluation Methods",
                        "items": [
                            "User survey",
                            "User interview",
                            "A/B testing",
                            "Log analysis",
                            "Think-aloud metrics",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Evaluation Metrics",
                        "items": [
                            "Task success rate",
                            "Search time",
                            "Number of queries",
                            "Click count",
                            "Session duration",
                            "Abandonment rate",
                            "Query reformulation rate",
                        ],
                    },
                    {
                        "kind": "pros",
                        "label": "Advantages",
                        "items": [
                            "Measures real user experience",
                            "Identifies usability problems",
                            "Measures task completion",
                            "Helps improve search UI",
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "unit-5",
        "roman": "Unit V",
        "title": "Web Search, Mining & Privacy-Aware Retrieval",
        "accent": "#fbbf24",
        "topics": [
            {
                "num": "01",
                "title": "Search Engine Architecture",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Core Pipeline",
                        "steps": [
                            "Web Crawler",
                            "Indexing",
                            "Query Processing",
                            "Ranking",
                            "Search Results Display",
                        ],
                    }
                ],
            },
            {
                "num": "02",
                "title": "Web Crawler Architecture & Strategies",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Architecture of a Web Crawler",
                        "steps": [
                            "Seed URLs",
                            "URL Frontier / Queue",
                            "URL Scheduler",
                            "Downloader",
                            "Parser",
                            "Duplicate Elimination",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Crawling Strategies",
                        "items": [
                            "Breadth-first crawling",
                            "Depth-first crawling",
                            "Priority-based crawling",
                            "Focused crawling",
                        ],
                    },
                    {
                        "kind": "cons",
                        "label": "Challenges",
                        "items": [
                            "Vast scale of web",
                            "Duplicate content",
                            "Dynamic content",
                            "Spider traps",
                            "Server load",
                            "Content churn",
                            "Access barriers",
                        ],
                    },
                ],
            },
            {
                "num": "03",
                "title": "PageRank and HITS Algorithms",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Key Stages",
                        "steps": [
                            "Graph Extraction",
                            "Matrix Construction",
                            "Iterative Score Propagation",
                            "Vector Normalization",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Working",
                        "steps": [
                            "Graph Initialization",
                            "Iterative Propagation",
                            "Normalization",
                            "Convergence Check",
                            "Output Generation",
                            "Result Integration",
                        ],
                    },
                ],
            },
            {
                "num": "04",
                "title": "Web Mining (Content, Structure & Usage)",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Web Content Mining — Types",
                        "items": ["Unstructured text", "Multimedia data", "Semi-structured / structured data"],
                    },
                    {
                        "kind": "flow",
                        "label": "Web Content Mining — Working",
                        "steps": [
                            "Data Collection",
                            "Data Extraction",
                            "Preprocessing",
                            "Pattern Discovery",
                            "Knowledge Output",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Web Structure Mining (Inter & Intra-Page Structure)",
                        "steps": [
                            "Graph Modeling",
                            "Link Extraction",
                            "Graph Analysis",
                            "Ranking",
                            "Authority Rank",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Web Usage Mining — Data Sources",
                        "items": [
                            "Web server logs",
                            "Client-side clickstreams",
                            "Sessions & cookies",
                            "User account profiles",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Web Usage Mining — Working",
                        "steps": [
                            "Data Collection",
                            "Data Cleaning",
                            "User & Session Identification",
                            "Pattern Discovery",
                            "Pattern Analysis",
                        ],
                    },
                ],
            },
            {
                "num": "05",
                "title": "SEO (Search Engine Optimization)",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Working",
                        "steps": [
                            "Web Crawling",
                            "Indexing",
                            "Ranking Algorithm",
                            "SERP Presentation",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Key SEO Signals",
                        "items": ["Keywords", "Backlinks", "Content quality", "Metadata"],
                    },
                ],
            },
            {
                "num": "06",
                "title": "Web Spam",
                "blocks": [
                    {
                        "kind": "mnemonic",
                        "label": "Memory Cue",
                        "code": "K · C · L · H · D",
                        "expansion": "Keyword stuffing · Cloaking · Link spam · Hidden text & links · Duplicate pages",
                    },
                    {
                        "kind": "tags",
                        "label": "Types of Web Spam",
                        "items": [
                            "Keyword stuffing",
                            "Cloaking",
                            "Link spam",
                            "Hidden text and links",
                            "Duplicate pages",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Techniques to Detect",
                        "items": [
                            "Content analysis",
                            "Link graph analysis",
                            "Machine learning",
                            "Behavioral analysis",
                            "Manual quality audits",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Techniques to Prevent",
                        "items": [
                            "Algorithmic filtering",
                            "Link devaluation",
                            "Canonicalization",
                            "Portals & alerts",
                            "Community reporting channels",
                        ],
                    },
                ],
            },
            {
                "num": "07",
                "title": "Misinformation Retrieval & Detection",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Retrieval Working",
                        "steps": [
                            "Query Formation",
                            "Multi-Source Crawling",
                            "Candidate Filtering",
                            "Evidence Collection",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Misinformation Detection Pipeline",
                        "steps": [
                            "Claim Extraction",
                            "Source Reputation Evaluation",
                            "Evidence Verify & Stance Detection",
                            "Content & Style Analysis",
                            "Classification Label Output",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Key Tech to Identify Unreliable Info",
                        "items": [
                            "Fact-check database",
                            "NLP and stance detection",
                            "ML and DL classifiers",
                            "Source credibility & provenance analysis",
                            "Evidence-based retrieval",
                            "Multimedia & deepfake verification",
                        ],
                    },
                    {
                        "kind": "cons",
                        "label": "Challenges",
                        "items": [
                            "High information velocity",
                            "Massive scale and modality breadth",
                            "Context dependent",
                            "Breaking news problem",
                            "Adversarial generative AI",
                            "Algorithmic bias",
                            "Multilingual disparities",
                        ],
                    },
                ],
            },
            {
                "num": "08",
                "title": "Privacy-Aware Search",
                "blocks": [
                    {
                        "kind": "cons",
                        "label": "Major Threats",
                        "items": [
                            "Identity disclosure",
                            "Query disclosure",
                            "Location tracking",
                            "Search history profiling",
                            "Data leaks",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Anonymization Techniques",
                        "items": [
                            "Data masking",
                            "Generalization",
                            "Suppression",
                            "Pseudonymization",
                            "Differential privacy",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Working",
                        "steps": [
                            "Query Submit",
                            "Query Processing",
                            "Anonymization",
                            "Search Execution & Retrieval",
                            "Result Delivery",
                        ],
                    },
                ],
            },
            {
                "num": "09",
                "title": "Fair Ranking",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Working",
                        "steps": [
                            "Input",
                            "Retrieve Candidates",
                            "Relevance Scoring",
                            "Fairness Evaluation",
                            "Re-Ranking",
                            "Final Result",
                        ],
                    }
                ],
            },
        ],
    },
    {
        "id": "unit-6",
        "roman": "Unit VI",
        "title": "Advanced & Emerging Retrieval Systems",
        "accent": "#fb7185",
        "topics": [
            {
                "num": "01",
                "title": "Federated Search & Source Selection",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Process",
                        "steps": [
                            "User Query",
                            "Source Selection",
                            "Query Distribution",
                            "Result Retrieval",
                            "Result Merging",
                            "Unified List",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Techniques",
                        "items": [
                            "Database selection",
                            "Query routing",
                            "Collection statistics",
                            "Result merging",
                            "Rank aggregation",
                        ],
                    },
                ],
            },
            {
                "num": "02",
                "title": "Multimedia Retrieval",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Image Retrieval (CBIR)",
                        "items": [
                            "Color histogram",
                            "Texture analysis",
                            "Shape analysis",
                            "CNN / Deep embeddings",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Audio Retrieval",
                        "items": [
                            "Pitch, frequency & amplitude",
                            "MFCC (Mel-Frequency Cepstral Coefficients)",
                            "Audio fingerprinting",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Video Retrieval",
                        "items": [
                            "Shot detection",
                            "Keyframe extraction",
                            "Object / action detection",
                            "Speech recognition (ASR)",
                        ],
                    },
                    {
                        "kind": "table",
                        "label": "Comparison Across Modalities",
                        "headers": ["Input Media", "Core Features", "Processing", "Example"],
                        "rows": [
                            ["Image", "Color, texture, shape, ViT/CLIP", "Segmentation & feature extraction", "Google Lens / Reverse Image"],
                            ["Audio", "MFCCs, pitch, spectrogram peaks", "STFT & acoustic fingerprinting / ASR", "Shazam / Voice clip search"],
                            ["Video", "Keyframes, motion, audio & captions", "Shot boundary + multimodal fusion", "YouTube moment search"],
                        ],
                    },
                ],
            },
            {
                "num": "03",
                "title": "Knowledge Graphs & Semantic Search",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Knowledge Graph Components",
                        "items": [
                            "Node (Entity)",
                            "Edge (Relationship)",
                            "Attribute (Property)",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Semantic Search Process",
                        "steps": [
                            "User Query",
                            "Query Understanding (Intent / NER)",
                            "Semantic Representation (Embeddings / KG)",
                            "Similarity Matching",
                            "Ranking",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Techniques",
                        "items": [
                            "NLP & Transformers",
                            "Word / Sentence embeddings",
                            "Knowledge graphs",
                            "Named Entity Recognition (NER)",
                        ],
                    },
                ],
            },
            {
                "num": "04",
                "title": "RAG (Retrieval-Augmented Generation)",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Process",
                        "steps": [
                            "User Query",
                            "Query Embedding",
                            "Information Retrieval",
                            "Context Extraction",
                            "Context Augmentation",
                            "Response Generation",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Core Components",
                        "items": [
                            "Knowledge base",
                            "Embedding model",
                            "Vector database",
                            "Retriever",
                            "Prompt template",
                            "LLM",
                        ],
                    },
                ],
            },
            {
                "num": "05",
                "title": "AI-Powered Search",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Process",
                        "steps": [
                            "User Query",
                            "NLP & Query Understanding",
                            "Hybrid Retrieval",
                            "AI Ranking",
                            "Results / LLM Answer",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Technologies",
                        "items": [
                            "NLP",
                            "Machine Learning (LTR)",
                            "Deep Learning / Transformers",
                            "Knowledge Graphs",
                            "Vector Embeddings",
                            "Large Language Models (LLMs)",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Key Techniques",
                        "items": [
                            "Query understanding",
                            "Semantic search",
                            "Personalized search",
                            "Intelligent ranking",
                            "Natural language answer generation",
                        ],
                    },
                ],
            },
            {
                "num": "06",
                "title": "Collaborative Filtering",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Process",
                        "steps": [
                            "Collect User-Item Data (Ratings, Clicks, Buys)",
                            "Compute User / Item Similarities (Cosine / Pearson / SVD)",
                            "Predict Missing Ratings (Weighted Average)",
                            "Recommend Top Items (Highest Predicted Score)",
                        ],
                    },
                    {
                        "kind": "table",
                        "label": "Memory-Based CF: User-Based vs. Item-Based",
                        "headers": ["Feature", "User-Based CF", "Item-Based CF"],
                        "rows": [
                            ["Similarity Computed Between", "Pairs of users (rows)", "Pairs of items (columns)"],
                            ["Core Idea", "Users like you also liked X", "Items similar to ones you liked"],
                            ["Stability & Scalability", "Less stable (user tastes change fast)", "More stable & scalable offline"],
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Model-Based CF & Example Rating Matrix",
                        "items": [
                            "Matrix Factorization / SVD",
                            "Rating Matrix: Users A, B, C × Items (e.g., Avengers, Iron Man, Spider-Man)",
                        ],
                    },
                    {
                        "kind": "formulas",
                        "label": "Core Formulas",
                        "items": [
                            {
                                "name": "Cosine Similarity",
                                "tex": r"\text{sim}(u, v) = \frac{\vec{r}_u \cdot \vec{r}_v}{\|\vec{r}_u\|\,\|\vec{r}_v\|}",
                            },
                            {
                                "name": "Rating Prediction",
                                "tex": r"\hat{r}_{u,i} = \bar{r}_u + \frac{\sum_{v \in N_u} \text{sim}(u,v)\,(r_{v,i} - \bar{r}_v)}{\sum_{v \in N_u} |\text{sim}(u,v)|}",
                            },
                        ],
                    },
                ],
            },
            {
                "num": "07",
                "title": "Hybrid Filtering",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "Process",
                        "steps": [
                            "User & Item Data",
                            "Content-Based Engine + Collaborative Engine",
                            "Hybrid Combiner",
                            "Top-K Recommendations",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Types",
                        "items": [
                            "Weighted hybrid",
                            "Switching hybrid",
                            "Mixed hybrid",
                            "Feature combination hybrid",
                            "Cascade hybrid",
                        ],
                    },
                ],
            },
            {
                "num": "08",
                "title": "CARS (Context-Aware Recommender Systems)",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Context Types",
                        "items": ["Time", "Location", "Weather", "Device", "Activity", "Social context"],
                    },
                    {
                        "kind": "flow",
                        "label": "Process",
                        "steps": [
                            "User Preferences (History / Likes) + Contextual Signals (Time / Location)",
                            "Context Analysis + Recommender",
                            "Situation-Aware Results",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Approaches",
                        "items": ["Contextual pre-filtering", "Contextual post-filtering", "Contextual modeling"],
                    },
                    {
                        "kind": "pros",
                        "label": "Pros",
                        "items": [
                            "Higher situational relevance",
                            "Adapts dynamically to changing needs",
                            "Improves user engagement & satisfaction",
                        ],
                    },
                    {
                        "kind": "cons",
                        "label": "Cons",
                        "items": [
                            "Privacy risks (continuous GPS / activity tracking)",
                            "Context inaccuracy (noisy GPS or wrong mood inference)",
                            "Higher algorithmic & data-collection complexity",
                        ],
                    },
                ],
            },
            {
                "num": "09",
                "title": "Bias & Fairness in Search & Ranking",
                "blocks": [
                    {
                        "kind": "tags",
                        "label": "Bias Types",
                        "items": [
                            "Data bias",
                            "Popularity bias",
                            "Position bias",
                            "Algorithmic bias",
                            "Representation bias",
                        ],
                    },
                    {
                        "kind": "flow",
                        "label": "Bias Propagation Loop",
                        "steps": [
                            "Biased Historical Data",
                            "Ranking Model Learns Skewed Patterns",
                            "Biased Top Results",
                            "Skewed User Clicks (Feedback Loop)",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Fairness Principles",
                        "items": [
                            "Equal opportunity",
                            "Non-discrimination",
                            "Representation",
                            "Transparency",
                            "Accountability",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Mitigation Techniques",
                        "items": [
                            "Balanced & representative training data",
                            "Fair ranking / re-ranking algorithms",
                            "Regular bias auditing",
                            "Diversity-aware ranking",
                            "Human oversight (HITL)",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "Key Domains",
                        "items": ["Job portals", "E-commerce", "News & Search"],
                    },
                ],
            },
            {
                "num": "10",
                "title": "Filter Bubbles & Transparency",
                "blocks": [
                    {
                        "kind": "flow",
                        "label": "How Filter Bubbles Form",
                        "steps": [
                            "User Activity (Clicks, Watch Time)",
                            "Personalization Model (Learns Narrow Profile)",
                            "Repetitive Recommendations (Serves Similar Items Only)",
                            "Filter Bubble (Low Diversity / Isolation)",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "How to Reduce Filter Bubbles",
                        "items": [
                            "Diversity-aware recommendations",
                            "User control",
                            "Exploration-based recommendations",
                            "Transparent explanations",
                            "Multi-source exposure",
                        ],
                    },
                    {
                        "kind": "tags",
                        "label": "How to Improve Transparency",
                        "items": [
                            "Explainable AI (XAI: LIME, SHAP)",
                            "Ranking explanations",
                            "Algorithm auditing",
                            "User feedback controls",
                            "Clear privacy & data policies",
                        ],
                    },
                ],
            },
        ],
    },
]


def main() -> None:
    total_topics = 0
    for unit in UNITS:
        for t in unit["topics"]:
            slug = f"{t['num']}-{t['title'].lower()}"
            slug = "".join(ch if ch.isalnum() else "-" for ch in slug)
            while "--" in slug:
                slug = slug.replace("--", "-")
            slug = slug.strip("-")
            t["id"] = f"{unit['id']}--{slug}"
            # Build plain search string
            parts = [unit["roman"], unit["title"], t["title"]]
            for blk in t["blocks"]:
                parts.append(blk.get("label", ""))
                if blk["kind"] == "flow":
                    parts.extend(blk["steps"])
                elif blk["kind"] in ("tags", "pros", "cons"):
                    parts.extend(blk["items"])
                elif blk["kind"] == "table":
                    parts.extend(blk["headers"])
                    for r in blk["rows"]:
                        parts.extend(r)
                elif blk["kind"] == "formulas":
                    for item in blk["items"]:
                        parts.append(item["name"])
                        parts.append(item["tex"])
                elif blk["kind"] == "mnemonic":
                    parts.append(blk["code"])
                    parts.append(blk["expansion"])
            t["plain"] = " ".join(parts)
            total_topics += 1

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "courseTitle": "ISR Revision Points",
        "courseSubtitle": "Rapid Exam Cheat Sheet (Units I–VI)",
        "totalTopics": total_topics,
        "units": UNITS,
    }
    OUT_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Generated {OUT_PATH} with {len(UNITS)} units and {total_topics} revision topics.")


if __name__ == "__main__":
    main()
