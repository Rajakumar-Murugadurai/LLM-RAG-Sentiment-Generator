# -*- coding: utf-8 -*-
"""Generate complete project documentation Word file"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import os

doc = Document()
for s in doc.sections:
    s.top_margin = Cm(2); s.bottom_margin = Cm(2)
    s.left_margin = Cm(2.5); s.right_margin = Cm(2.5)
style = doc.styles['Normal']
style.font.name = 'Calibri'; style.font.size = Pt(11)

def H(text, level=1):
    h = doc.add_heading(text, level=level)
    for r in h.runs: r.font.color.rgb = RGBColor(15, 52, 96)

def T(text): doc.add_paragraph(text)

def B(items):
    for item in items: doc.add_paragraph(item, style='List Bullet')

def add_tbl(headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Light Grid Accent 1'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        t.rows[0].cells[i].text = h
        for p in t.rows[0].cells[i].paragraphs:
            for r in p.runs: r.bold = True; r.font.size = Pt(10)
    for row_data in rows:
        row = t.add_row()
        for i, val in enumerate(row_data):
            row.cells[i].text = val
            for p in row.cells[i].paragraphs:
                for r in p.runs: r.font.size = Pt(10)

# ═══ COVER PAGE ═══
for _ in range(4): doc.add_paragraph()
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('AI-Powered Restaurant Management System'); r.font.size = Pt(28); r.bold = True; r.font.color.rgb = RGBColor(15, 52, 96)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Indo-Italian Restaurant'); r.font.size = Pt(20); r.font.color.rgb = RGBColor(232, 197, 71)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('\nAn End-to-End NLP-based AI Application\nfor the Restaurant Management Domain'); r.font.size = Pt(14); r.font.color.rgb = RGBColor(100, 100, 100)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('\nBuilt with Streamlit \u2022 HuggingFace Transformers \u2022 FAISS \u2022 Sentence-Transformers'); r.font.size = Pt(11); r.italic = True
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('\n\nGroup ID: <Your Group ID>'); r.font.size = Pt(14); r.bold = True
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Date: April 2026'); r.font.size = Pt(12)
doc.add_page_break()

# ═══ TABLE OF CONTENTS ═══
H('Table of Contents')
toc = ['1. Project Overview',
       '2. Domain: Restaurant Management \u2014 Real-World Context',
       '3. What is Natural Language Processing (NLP)?',
       '4. NLP Sub-Tasks: Where & How They Are Used',
       '   4.1 Sentiment Analysis \u2014 Where & How',
       '   4.2 Text Generation \u2014 Where & How',
       '   4.3 Question Answering (RAG) \u2014 Where & How',
       '5. LLM/SLM Models Used \u2014 Detailed Breakdown',
       '6. HuggingFace in Our AI Application',
       '7. Interactive & Demonstrable Application (Streamlit)',
       '8. System Architecture',
       '9. Project Structure & Technology Stack',
       '10. Section I: AI Application (3 NLP Sub-Tasks)',
       '   10.1 Sentiment Analysis', '   10.2 Text Generation',
       '   10.3 RAG Chatbot \u2014 Bella AI Assistant',
       '11. Section II: Fine-Tuning',
       '12. Section III: RAG Model',
       '13. Web Application Design',
       '14. Bella \u2014 AI Chatbot Features (29 Handlers)',
       '15. Screenshots',
       '16. Group Member Contributions',
       '17. Conclusion']
for item in toc:
    p = doc.add_paragraph(item); p.paragraph_format.space_after = Pt(2)
doc.add_page_break()

# ═══ 1. PROJECT OVERVIEW ═══
H('1. Project Overview')
T('This project presents an AI-Powered Restaurant Management System for the "Indo-Italian Restaurant" \u2014 a premium Indo-Italian fusion restaurant located in Chennai District, TamilNadu. The system is built as an interactive Streamlit web application that leverages Natural Language Processing (NLP) to address practical challenges in restaurant operations, customer engagement, and information retrieval.')
T('The application integrates three core NLP sub-tasks \u2014 Sentiment Analysis, Text Generation, and Retrieval-Augmented Generation (RAG) \u2014 into a cohesive, unified platform. It features a professional restaurant website with role-based access (Customer/Admin), an AI chatbot assistant named "Bella" with 29 conversation handlers, and fine-tuned models for domain-specific performance.')
T('Key Highlights:')
B(['Single-page Streamlit app with 6 sections (Home, Menu, Testimonials, About & Contact, Sentiment Analysis, Text Generator)',
   'Role-based access: Customers see the restaurant website + AI chatbot; Admins get NLP tools',
   '60+ menu items across 8 categories including unique Indo-Italian Fusion dishes',
   'Bella AI Assistant with animated girl chef character, 29 chitchat handlers, and RAG-powered knowledge base Q&A',
   'All models are free, open-source HuggingFace models running locally \u2014 no API keys or cloud costs'])
doc.add_page_break()

# ═══════════════════════════════════════════════════════════════
# 2. DOMAIN: RESTAURANT MANAGEMENT — DETAILED REAL-WORLD CONTEXT
# ═══════════════════════════════════════════════════════════════
H('2. Domain: Restaurant Management \u2014 Real-World Context')

H('2.1 Why Restaurant Management?', 2)
T('The restaurant industry is one of the largest and most competitive sectors globally. In India alone, the food services industry is valued at over \u20b95.99 lakh crore (USD $72 billion) as of 2025, with over 7.5 million restaurants operating across the country. This massive scale brings significant operational challenges that AI can address.')

T('Restaurant management involves a complex ecosystem of interconnected activities:')
B(['Customer Experience Management \u2014 Ensuring every diner has a positive, memorable experience from reservation to payment.',
   'Menu Engineering \u2014 Designing menus that are visually appealing, descriptively enticing, and strategically priced to maximize revenue.',
   'Feedback & Reputation Management \u2014 Monitoring online reviews on Google, Zomato, Swiggy, and social media to maintain brand image.',
   'Staff Coordination \u2014 Managing kitchen staff, servers, and delivery personnel efficiently.',
   'Marketing & Social Media \u2014 Creating engaging content for Instagram, Facebook, and food blogs to attract new customers.',
   'Customer Support \u2014 Handling thousands of repetitive queries daily about menu, timings, reservations, dietary options, and delivery.'])

H('2.2 Real-World Challenges We Address', 2)

p = doc.add_paragraph(); r = p.add_run('Challenge 1 \u2014 Review Overload: '); r.bold = True; p.add_run('A typical restaurant receives 50-200+ online reviews per month across platforms like Google, Zomato, and Swiggy. Manually reading, categorizing, and responding to each review is humanly impossible. Negative reviews left unaddressed can damage reputation. Our AI-powered Sentiment Analysis automatically classifies every review into 1-5 stars, flagging negative ones for immediate attention.')

p = doc.add_paragraph(); r = p.add_run('Challenge 2 \u2014 Content Creation Bottleneck: '); r.bold = True; p.add_run('Restaurants need fresh, creative descriptions for menu cards, Instagram posts, food delivery app listings, seasonal specials, and promotional campaigns. Hiring a professional copywriter is expensive (\u20b930,000-50,000/month). Our Text Generation module uses GPT-2 to instantly generate multiple creative descriptions for any dish, saving time and money.')

p = doc.add_paragraph(); r = p.add_run('Challenge 3 \u2014 Repetitive Customer Queries: '); r.bold = True; p.add_run('Studies show that 80% of customer inquiries are repetitive: "What are your hours?", "Do you deliver?", "Is parking available?", "Do you have vegan options?", "How much is the Truffle Risotto?". Hiring a 24/7 customer support team costs \u20b91-2 lakhs/month. Our RAG Chatbot (Bella) answers all these questions instantly, accurately, and 24/7 \u2014 completely free.')

H('2.3 Our Restaurant: Indo-Italian Restaurant', 2)
T('We chose a unique "Indo-Italian Fusion" concept \u2014 a restaurant that blends authentic Italian cuisine with beloved Indian flavors. This is a growing trend in Indian metros like Chennai, Mumbai, and Bangalore.')
add_tbl(['Attribute', 'Details'], [
    ['Name', 'Indo-Italian Restaurant'],
    ['Location', 'Chennai District, TamilNadu, India'],
    ['Concept', 'Premium Indo-Italian Fusion Dining'],
    ['Established', '2015 by the Rossi Family'],
    ['Head Chef', 'Chef Marco Rossi (trained in Florence, 15+ years experience)'],
    ['Seating', '120 guests (main dining + outdoor patio + 2 private rooms)'],
    ['Menu', '60+ dishes across 8 categories including unique Fusion items'],
    ['Price Range', '\u20b9249 \u2013 \u20b92,599 per item'],
    ['Delivery', 'Swiggy, Zomato, own delivery (5-km radius)'],
    ['Payments', 'Cash, Cards, UPI, PhonePe, Google Pay'],
    ['Awards', 'Best Italian Restaurant 2024, FSSAI A-Grade Rating'],
])
doc.add_page_break()

# ═══════════════════════════════════════════════════════════════
# 3. WHAT IS NATURAL LANGUAGE PROCESSING (NLP)?
# ═══════════════════════════════════════════════════════════════
H('3. What is Natural Language Processing (NLP)?')

T('Natural Language Processing (NLP) is a branch of Artificial Intelligence (AI) that focuses on the interaction between computers and human language. It enables machines to read, understand, interpret, and generate human language in a meaningful and useful way.')

H('3.1 Why NLP for Restaurant Management?', 2)
T('Restaurants generate and consume enormous amounts of text data every day:')
B(['Customer reviews (Google, Zomato, Swiggy, TripAdvisor) \u2014 unstructured text expressing opinions',
   'Menu descriptions \u2014 creative text that influences purchase decisions',
   'Customer queries \u2014 natural language questions via phone, chat, social media',
   'Marketing content \u2014 social media posts, email newsletters, promotional copy',
   'Operational documents \u2014 SOPs, training manuals, policy documents'])
T('NLP allows us to automate the processing of all this text data, extracting insights (sentiment), generating content (descriptions), and answering questions (chatbot) \u2014 all without human intervention.')

H('3.2 NLP Techniques Used in This Project', 2)
add_tbl(['NLP Technique', 'Description', 'Our Usage'], [
    ['Text Classification', 'Categorizing text into predefined labels (e.g., positive/negative)', 'Sentiment Analysis \u2014 classifying reviews into 1-5 star ratings'],
    ['Text Generation', 'Producing new, coherent text based on a prompt', 'Menu Description Generator \u2014 creating creative dish descriptions'],
    ['Extractive QA', 'Finding the exact answer span within a given context passage', 'RAG Chatbot \u2014 extracting answers from restaurant knowledge base'],
    ['Text Embedding', 'Converting text into numerical vectors for similarity comparison', 'RAG retrieval \u2014 finding relevant document chunks for a user query'],
    ['Tokenization', 'Breaking text into tokens (words/subwords) for model input', 'All models use tokenization as preprocessing step'],
    ['Transfer Learning', 'Using pre-trained models and adapting them to new tasks', 'Fine-tuning DistilBERT on Yelp restaurant reviews'],
])

H('3.3 NLP Pipeline Flow in Our Application', 2)
B(['Input: User provides text (review, dish name, or question)',
   'Preprocessing: Text is tokenized into subwords using model-specific tokenizers (BERT WordPiece, GPT-2 BPE)',
   'Encoding: Tokens are converted to numerical embeddings (768-dim for BERT, 384-dim for MiniLM)',
   'Processing: Model performs the specific task (classification, generation, or extraction)',
   'Output: Structured result (star rating, generated text, or extracted answer)',
   'Postprocessing: Results are formatted with emojis, markdown, and structured layout for display'])
doc.add_page_break()

# ═══════════════════════════════════════════════════════════════
# 4. NLP SUB-TASKS: WHERE & HOW THEY ARE USED
# ═══════════════════════════════════════════════════════════════
H('4. NLP Sub-Tasks: Where & How They Are Used in Our Application')

T('We selected three NLP sub-tasks that directly address the three real-world challenges identified in the restaurant domain. Each sub-task is not standalone \u2014 they work together as a cohesive system for unified restaurant management.')

H('4.1 Sentiment Analysis \u2014 Where & How', 2)
add_tbl(['Aspect', 'Details'], [
    ['What it does', 'Classifies customer review text into 1 to 5 star ratings with confidence percentages'],
    ['Where it is used', 'Admin Dashboard \u2192 "Sentiment Analysis" page (Admin role only)'],
    ['Real-world scenario', 'Admin pastes a Google/Zomato review \u2192 AI instantly tells if it is positive (4-5 stars), neutral (3 stars), or negative (1-2 stars)'],
    ['Model', 'nlptown/bert-base-multilingual-uncased-sentiment (BERT-based, supports 6 languages)'],
    ['Fine-tuned model', 'distilbert-base-uncased fine-tuned on 5,000 Yelp restaurant reviews'],
    ['Input', 'Free-text customer review (e.g., "The pasta was divine!") or pre-built sample buttons'],
    ['Output', 'Star rating (1-5) + Confidence % + Color indicator (green/yellow/red) + Bar chart distribution'],
    ['Business value', 'Saves 10+ hours/week of manual review reading; instantly flags negative feedback for action'],
])

H('4.2 Text Generation \u2014 Where & How', 2)
add_tbl(['Aspect', 'Details'], [
    ['What it does', 'Generates creative text descriptions for restaurant dishes based on a prompt'],
    ['Where it is used', 'Admin Dashboard \u2192 "Menu Text Generator" page (Admin role only)'],
    ['Real-world scenario', 'Admin types "Truffle Mushroom Risotto" \u2192 AI generates 3 creative menu descriptions, social media posts, or chef\'s special announcements'],
    ['Model', 'GPT-2 (124M parameters) \u2014 OpenAI\'s open-source autoregressive language model'],
    ['Input', 'Dish name + Template selection (Menu Description / Social Media / Chef\'s Special) + Creativity slider'],
    ['Output', '3 unique generated text options with adjustable length and creativity'],
    ['Business value', 'Replaces expensive copywriter (\u20b930-50K/month); generates content in seconds instead of hours'],
])

H('4.3 Question Answering (RAG Chatbot) \u2014 Where & How', 2)
add_tbl(['Aspect', 'Details'], [
    ['What it does', 'Answers customer questions by retrieving relevant info from restaurant documents and extracting precise answers'],
    ['Where it is used', 'Every page of the website \u2192 Bella AI Chatbot (bottom of page + sidebar) \u2014 available to all users'],
    ['Real-world scenario', 'Customer asks "Do you have vegan options?" \u2192 Bella retrieves dietary section and lists vegan dishes with prices'],
    ['Models', 'sentence-transformers/all-MiniLM-L6-v2 (embeddings) + deepset/minilm-uncased-squad2 (QA extraction)'],
    ['Input', 'Natural language question typed in chat input bar'],
    ['Output', 'Formatted answer with emojis, bullet points, prices, and structured information'],
    ['Special features', '29 chitchat handlers + availability detection + not-found handling + formatted menu display'],
    ['Business value', 'Replaces 24/7 customer support team (\u20b91-2 lakhs/month); answers queries instantly and accurately'],
])

T('')
H('How the 3 Sub-Tasks Work Together:', 2)
T('The three sub-tasks form a unified restaurant management AI system:')
B(['Customers interact with Bella (QA/RAG) to explore menu, check hours, and ask questions \u2192 This increases engagement and reduces phone calls.',
   'Customers leave reviews after dining \u2192 Admins use Sentiment Analysis to automatically classify and prioritize feedback.',
   'Admins use Text Generation to create fresh menu descriptions and social media content \u2192 This attracts new customers, completing the cycle.'])
doc.add_page_break()

# ═══════════════════════════════════════════════════════════════
# 5. LLM/SLM MODELS USED — DETAILED BREAKDOWN
# ═══════════════════════════════════════════════════════════════
H('5. LLM/SLM Models Used \u2014 Detailed Breakdown')

T('We use 5 pre-trained models, all of which are Small Language Models (SLMs) from the HuggingFace Hub. SLMs are preferred over Large Language Models (LLMs like GPT-4, Claude, Llama-70B) because they run locally on CPU, are free, and have no API rate limits.')

H('Model 1: nlptown/bert-base-multilingual-uncased-sentiment', 2)
add_tbl(['Property', 'Value'], [
    ['Task', 'Sentiment Analysis (Text Classification)'],
    ['Architecture', 'BERT (Bidirectional Encoder Representations from Transformers)'],
    ['Parameters', '~110M'],
    ['Training Data', 'Product reviews in 6 languages (English, Dutch, German, French, Spanish, Italian)'],
    ['Output', '5 classes: 1 star, 2 stars, 3 stars, 4 stars, 5 stars'],
    ['Where used', 'Sentiment Analysis page (Admin) \u2014 classifies customer reviews'],
    ['Why chosen', 'Pre-trained specifically on review data; multilingual; good accuracy on restaurant reviews'],
    ['Source', 'HuggingFace Hub: huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment'],
])

H('Model 2: GPT-2 (124M)', 2)
add_tbl(['Property', 'Value'], [
    ['Task', 'Text Generation'],
    ['Architecture', 'GPT (Generative Pre-trained Transformer) \u2014 autoregressive decoder-only'],
    ['Parameters', '124M (smallest GPT-2 variant)'],
    ['Training Data', 'WebText \u2014 8 million web pages (40GB of text)'],
    ['Output', 'Generated continuation text based on input prompt'],
    ['Where used', 'Menu Text Generator page (Admin) \u2014 generates dish descriptions, social media posts'],
    ['Why chosen', 'Open-source, fully free, runs on CPU; good creative text generation quality'],
    ['Source', 'HuggingFace Hub: huggingface.co/gpt2'],
])

H('Model 3: deepset/minilm-uncased-squad2', 2)
add_tbl(['Property', 'Value'], [
    ['Task', 'Extractive Question Answering'],
    ['Architecture', 'MiniLM (distilled from BERT, optimized for speed)'],
    ['Parameters', '~33M'],
    ['Training Data', 'SQuAD 2.0 (Stanford Question Answering Dataset \u2014 100K+ question-answer pairs)'],
    ['Output', 'Answer span extracted from context + confidence score'],
    ['Where used', 'RAG Chatbot (Bella) \u2014 extracts answers from retrieved restaurant manual chunks'],
    ['Why chosen', 'Very fast inference; trained on QA data; small model size ideal for CPU'],
    ['Source', 'HuggingFace Hub: huggingface.co/deepset/minilm-uncased-squad2'],
])

H('Model 4: sentence-transformers/all-MiniLM-L6-v2', 2)
add_tbl(['Property', 'Value'], [
    ['Task', 'Text Embedding (Semantic Similarity)'],
    ['Architecture', 'MiniLM with mean pooling \u2014 produces 384-dimensional vectors'],
    ['Parameters', '~22M'],
    ['Training Data', '1 billion+ sentence pairs for semantic similarity'],
    ['Output', '384-dimensional float vector per input text'],
    ['Where used', 'RAG pipeline \u2014 embeds document chunks and user queries for FAISS similarity search'],
    ['Why chosen', 'Best quality-to-speed ratio; tiny model; 384-dim vectors are efficient for FAISS'],
    ['Source', 'HuggingFace Hub: huggingface.co/sentence-transformers/all-MiniLM-L6-v2'],
])

H('Model 5: distilbert-base-uncased (Fine-Tuned)', 2)
add_tbl(['Property', 'Value'], [
    ['Task', 'Sentiment Analysis (Fine-Tuned for Restaurant Domain)'],
    ['Architecture', 'DistilBERT (distilled from BERT \u2014 40% smaller, 60% faster)'],
    ['Parameters', '~66M'],
    ['Fine-Tuning Data', 'yelp_review_full from HuggingFace Datasets (5,000 training + 1,000 test samples)'],
    ['Output', '5 classes: 1-5 star ratings'],
    ['Where used', 'Sentiment Analysis page (Admin) \u2014 toggle between base BERT and fine-tuned DistilBERT'],
    ['Why chosen', 'Smaller than BERT; faster training on CPU; good baseline for fine-tuning'],
    ['Source', 'HuggingFace Hub: huggingface.co/distilbert-base-uncased'],
])
doc.add_page_break()

# ═══════════════════════════════════════════════════════════════
# 6. HUGGINGFACE IN OUR AI APPLICATION
# ═══════════════════════════════════════════════════════════════
H('6. Where HuggingFace is Used in Our AI Application')

T('HuggingFace is the central AI platform powering our entire application. It provides the ecosystem of models, libraries, and tools that make our AI features possible. Here is exactly where and how HuggingFace is used:')

H('6.1 HuggingFace Transformers Library', 2)
T('The "transformers" Python package (by HuggingFace) is used for loading and running all our NLP models:')
add_tbl(['Usage', 'Code Location', 'HuggingFace Component'], [
    ['Sentiment Analysis pipeline', 'utils/models.py \u2192 load_sentiment_pipeline()', 'transformers.pipeline("sentiment-analysis", model="nlptown/...")'],
    ['Text Generation pipeline', 'utils/models.py \u2192 load_text_generator()', 'transformers.pipeline("text-generation", model="gpt2")'],
    ['QA Model loading', 'utils/models.py \u2192 load_qa_pipeline()', 'AutoModelForQuestionAnswering.from_pretrained("deepset/minilm-...")'],
    ['QA Tokenizer', 'utils/models.py \u2192 load_qa_pipeline()', 'AutoTokenizer.from_pretrained("deepset/minilm-uncased-squad2")'],
    ['Fine-tuning training', 'fine_tuning/fine_tune_sentiment.py', 'transformers.Trainer + TrainingArguments'],
    ['Model download & caching', 'All model loads', 'Auto-downloads from HuggingFace Hub on first use; cached locally'],
])

H('6.2 HuggingFace Sentence-Transformers', 2)
T('The "sentence-transformers" package (built on top of HuggingFace Transformers) is used for text embeddings:')
add_tbl(['Usage', 'Code Location', 'HuggingFace Component'], [
    ['Document chunk embedding', 'rag/vector_store.py', 'SentenceTransformer("all-MiniLM-L6-v2").encode(chunks)'],
    ['User query embedding', 'rag/rag_chain.py', 'SentenceTransformer("all-MiniLM-L6-v2").encode(query)'],
])

H('6.3 HuggingFace Datasets', 2)
T('The "datasets" package is used to download the Yelp restaurant review dataset for fine-tuning:')
add_tbl(['Usage', 'Code Location', 'HuggingFace Component'], [
    ['Download Yelp reviews', 'fine_tuning/dataset_prep.py', 'datasets.load_dataset("yelp_review_full")'],
    ['Dataset preprocessing', 'fine_tuning/fine_tune_sentiment.py', 'dataset.map(tokenize_function)'],
])

H('6.4 HuggingFace Hub (Model Repository)', 2)
T('All 5 models are hosted on the HuggingFace Hub \u2014 a free, open-source model repository with 500,000+ models. When our app starts, it automatically downloads each model from the Hub and caches it locally (~100-500MB per model). Subsequent runs use the cached version for fast startup.')

T('HuggingFace Hub URLs for our models:')
B(['huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment',
   'huggingface.co/gpt2',
   'huggingface.co/deepset/minilm-uncased-squad2',
   'huggingface.co/sentence-transformers/all-MiniLM-L6-v2',
   'huggingface.co/distilbert-base-uncased'])
doc.add_page_break()

# ═══════════════════════════════════════════════════════════════
# 7. INTERACTIVE & DEMONSTRABLE APPLICATION
# ═══════════════════════════════════════════════════════════════
H('7. Interactive & Demonstrable Application (Streamlit)')

T('The assignment requires the application to be "interactive and demonstrable (e.g., Streamlit app, web interface, or API-based system)." Our application exceeds this requirement with a full-featured, professionally designed Streamlit web application.')

H('7.1 Why Streamlit?', 2)
B(['Streamlit is a Python-first web framework designed specifically for data science and AI applications.',
   'It allows rapid prototyping \u2014 our entire app (800+ lines) runs as a single Python file.',
   'Built-in widgets: sliders, buttons, text inputs, charts, markdown rendering, and custom HTML/CSS.',
   'No JavaScript or frontend knowledge needed \u2014 everything is pure Python.',
   'Live reload: Changes to code are instantly reflected in the browser.',
   'Free and open-source with a large community.'])

H('7.2 Interactive Features in Our Application', 2)
add_tbl(['Feature', 'Page', 'Interactivity'], [
    ['Role Switcher', 'Sidebar (all pages)', 'Radio button to switch between Customer and Admin views instantly'],
    ['Navigation Menu', 'Sidebar', 'Click to navigate between Home, Menu, Testimonials, About, Sentiment, Text Gen'],
    ['Bella Chatbot', 'Every page (bottom)', 'Type any question \u2192 get instant AI-powered response'],
    ['Sentiment Analysis', 'Admin page', 'Type/paste review OR click sample buttons \u2192 see star rating + chart'],
    ['Text Generation', 'Admin page', 'Enter dish name + select template + adjust sliders \u2192 generate 3 descriptions'],
    ['Reservation Form', 'About & Contact', 'Fill in name, date, time, guests \u2192 submit reservation'],
    ['Sample Review Buttons', 'Sentiment page', 'Click pre-built reviews to quickly test the sentiment model'],
    ['Clear Chat', 'Sidebar', 'Button to reset Bella\'s conversation history'],
    ['Model Toggle', 'Sentiment page', 'Switch between base BERT and fine-tuned DistilBERT models'],
])

H('7.3 Demonstrability Highlights', 2)
T('The application can be demonstrated in under 10 minutes by following these steps:')
B(['Step 1: Start the app with "streamlit run app.py" \u2192 opens in browser automatically.',
   'Step 2: Show Home page \u2014 hero banner, info cards, signature dishes, testimonials.',
   'Step 3: Navigate to Menu \u2014 show 60+ items with prices in \u20b9 across 8 categories.',
   'Step 4: Chat with Bella \u2014 ask about menu, hours, delivery, vegan options, and unavailable items.',
   'Step 5: Switch to Admin \u2192 Sentiment Analysis \u2014 test positive, negative, and neutral reviews.',
   'Step 6: Text Generator \u2014 generate menu descriptions and social media posts.',
   'Step 7: Show About & Contact \u2014 reservation form, delivery info.',
   'Step 8: Explain RAG pipeline and fine-tuning architecture.'])

T('')
T('The application requires no API keys, no cloud services, no internet (after first model download), and no special hardware. It runs entirely on a standard laptop CPU.')
doc.add_page_break()

# ═══ 8. SYSTEM ARCHITECTURE (was 4) ═══
H('8. System Architecture')
T('The system follows a modular architecture with clear separation of concerns:')
B(['Frontend Layer: Streamlit web application with custom CSS/HTML, responsive design, role-based navigation, and animated SVG character.',
   'AI Layer: HuggingFace Transformers pipelines for sentiment analysis, text generation, and extractive question answering.',
   'RAG Layer: Sentence-Transformers + FAISS vector store for document retrieval, combined with extractive QA for answer generation.',
   'Chitchat Layer: 29 rule-based conversation handlers for greetings, small talk, FAQs, and direct factual answers.',
   'Knowledge Base: Restaurant operations manual (restaurant_manual.txt) containing menu (60+ items), hours, policies, dietary info, etc.',
   'Fine-Tuning Module: DistilBERT fine-tuned on Yelp restaurant reviews for domain-specific sentiment classification.'])

# ═══ 9. PROJECT STRUCTURE & TECH STACK (was 5+6) ═══
H('9. Project Structure & Technology Stack')
H('9.1 Project Structure', 2)
p = doc.add_paragraph()
r = p.add_run("""API2/
\u251c\u2500\u2500 app.py                    # Main Streamlit application (single-page, ~830 lines)
\u251c\u2500\u2500 requirements.txt          # Python dependencies
\u251c\u2500\u2500 fine_tuning/
\u2502   \u251c\u2500\u2500 dataset_prep.py       # Download & prepare Yelp dataset
\u2502   \u2514\u2500\u2500 fine_tune_sentiment.py# Fine-tune DistilBERT
\u251c\u2500\u2500 rag/
\u2502   \u251c\u2500\u2500 document_loader.py    # Load & chunk restaurant documents
\u2502   \u251c\u2500\u2500 vector_store.py       # FAISS vector store implementation
\u2502   \u2514\u2500\u2500 rag_chain.py          # RAG pipeline + 29 chitchat handlers
\u251c\u2500\u2500 knowledge_base/
\u2502   \u2514\u2500\u2500 restaurant_manual.txt # Restaurant operations manual (10 sections)
\u2514\u2500\u2500 utils/
    \u251c\u2500\u2500 __init__.py
    \u2514\u2500\u2500 models.py             # Centralized model loading""")
r.font.name = 'Consolas'; r.font.size = Pt(9)

H('9.2 Technology Stack', 2)
add_tbl(['Component', 'Technology', 'Purpose'], [
    ['Frontend', 'Streamlit 1.x', 'Interactive web interface with custom CSS/HTML'],
    ['NLP Models', 'HuggingFace Transformers 5.x', 'Sentiment, Generation, QA pipelines'],
    ['Embeddings', 'Sentence-Transformers 5.x', 'Text embeddings for RAG retrieval'],
    ['Vector Store', 'FAISS (faiss-cpu)', 'Similarity search over document chunks'],
    ['Fine-Tuning', 'HuggingFace Datasets + Trainer', 'Domain-specific model training'],
    ['Language', 'Python 3.14', 'Core programming language'],
    ['Deep Learning', 'PyTorch', 'Model inference and training'],
])
doc.add_page_break()

# ═══ 10. SECTION I: AI APPLICATION (was 7) ═══
H('10. Section I: AI Application (3 NLP Sub-Tasks)')

H('10.1 Sentiment Analysis (Admin Feature)', 2)
T('Purpose: Analyze customer reviews to classify satisfaction on a 1-5 star scale. This helps restaurant admins quickly identify positive, neutral, and negative feedback without reading every review manually.')
T('Model: nlptown/bert-base-multilingual-uncased-sentiment')
T('How it works:')
B(['Admin selects the Sentiment Analysis page from the sidebar (Admin role only).',
   'Admin types or pastes a customer review, or clicks one of the pre-defined sample review buttons.',
   'The BERT model processes the text and classifies it into 1-5 stars with per-class probability scores.',
   'Results are displayed with a large star rating, color-coded sentiment indicator (green=Positive, yellow=Neutral, red=Negative), and confidence percentage.',
   'A bar chart shows the probability distribution across all 5 star classes.',
   'If fine-tuned model is available, admin can toggle between base and fine-tuned models for comparison.'])
T('Sample Reviews Provided:')
B(['"The pasta was absolutely divine! Best Italian food in Chennai." \u2192 5 stars',
   '"Food was okay, nothing special. Service was slow." \u2192 2-3 stars',
   '"Waited 45 minutes for cold food. Never coming back." \u2192 1 star',
   '"Absolutely loved the Paneer Tikka Pizza! What a fusion!" \u2192 5 stars',
   '"Average experience, expected more for the price." \u2192 2-3 stars'])
T('\n[Screenshot: Insert Sentiment Analysis page screenshot here]')

H('10.2 Text Generation \u2014 Menu Description Generator (Admin Feature)', 2)
T("Purpose: Auto-generate creative menu descriptions, social media posts, and chef's special announcements for restaurant marketing. Saves hours of content writing.")
T('Model: GPT-2 (124M parameters)')
T('How it works:')
B(['Admin selects the Menu Text Generator page from the sidebar (Admin role only).',
   'Admin enters a dish name (e.g., "Truffle Mushroom Risotto").',
   'Selects a template: Menu Description, Social Media Post, or Chef\'s Special Announcement.',
   'Adjusts three parameters: Creativity (temperature 0.3-1.5), Max Length (50-200 tokens), Top-p (0.5-1.0).',
   'GPT-2 generates 3 unique creative text options.',
   'Admin picks the best one for their menu card, Instagram post, or in-store signage.'])
T('\n[Screenshot: Insert Text Generation page screenshot here]')

H('10.3 RAG Chatbot \u2014 Bella AI Assistant (Customer Feature)', 2)
T('Purpose: Provide instant, accurate answers to customer queries about the restaurant \u2014 menu items, prices, hours, reservations, dietary options, delivery, loyalty program, events, and more.')
T('Bella is an animated girl chef character (SVG) that appears in the sidebar and at the bottom of every page. She provides a friendly, interactive chat experience powered by a combination of rule-based chitchat handlers and Retrieval-Augmented Generation.')
T('Models: all-MiniLM-L6-v2 (embeddings) + deepset/minilm-uncased-squad2 (QA)')
T('How it works:')
B(['Customer types a question in the chat input bar at the bottom of any page.',
   'The system first checks 29 chitchat handlers for greetings, small talk, FAQs, and direct factual answers.',
   'If not a chitchat query, the question is embedded using Sentence-Transformers.',
   'FAISS retrieves the top-3 most relevant sections from the restaurant manual.',
   'The QA model extracts a precise answer from the retrieved context.',
   'If an item is not on the menu, Bella clearly says "not available" and suggests alternatives.',
   'For broad questions (e.g., "What\'s on the menu?"), the full section is formatted with bullet points and bold prices.',
   'Responses include emojis, markdown formatting, and structured information.'])
T('\n[Screenshot: Insert Bella Chatbot screenshot here]')
doc.add_page_break()

# ═══ 11. FINE-TUNING (was 8) ═══
H('11. Section II: Fine-Tuning')
T('We fine-tuned DistilBERT (distilbert-base-uncased) on the Yelp restaurant review dataset to create a domain-specific sentiment classifier optimized for restaurant reviews.')

H('Dataset', 2)
B(['Source: yelp_review_full from HuggingFace Datasets',
   'Size: 5,000 training samples + 1,000 test samples',
   'Classes: 5 (1-star to 5-star ratings)',
   'Preprocessing: Tokenized with DistilBERT tokenizer, max_length=256'])

H('Training Configuration', 2)
add_tbl(['Parameter', 'Value'], [
    ['Base Model', 'distilbert-base-uncased'],
    ['Epochs', '3'],
    ['Batch Size', '16'],
    ['Learning Rate', '2e-5'],
    ['Weight Decay', '0.01'],
    ['Evaluation Strategy', 'Per epoch'],
    ['Metrics', 'Accuracy + Weighted F1'],
    ['Hardware', 'CPU (no GPU required)'],
])
T('')
T('After fine-tuning, the Sentiment Analysis page allows admins to toggle between the base multilingual BERT model and the fine-tuned DistilBERT model for comparison.')
T('')
T('How to Run Fine-Tuning:')
p = doc.add_paragraph()
r = p.add_run('python fine_tuning/dataset_prep.py\npython fine_tuning/fine_tune_sentiment.py')
r.font.name = 'Consolas'; r.font.size = Pt(10)
T('\n[Screenshot: Insert Fine-Tuning toggle screenshot here]')
doc.add_page_break()

# ═══ 12. RAG MODEL (was 9) ═══
H('12. Section III: RAG (Retrieval-Augmented Generation) Model')

H('12.1 Knowledge Base', 2)
T('The knowledge base is the Indo-Italian Restaurant Operations Manual (restaurant_manual.txt) \u2014 a comprehensive document containing 10 sections:')
B(['General Information \u2014 Location (Chennai, TN), seating (120 guests), Chef Marco Rossi',
   'Operating Hours \u2014 Mon-Sun hours, lunch/dinner service, happy hour (20% off 4-6 PM)',
   'Menu Overview \u2014 60+ dishes across 8 categories with prices in INR (\u20b9)',
   'Dietary Accommodations \u2014 Gluten-free, vegan, nut-free, dairy-free, halal, Jain',
   'Reservations & Events \u2014 Online/phone booking, private dining, catering',
   'Loyalty Program \u2014 Bella Rewards (1 point per \u20b910, birthday dessert)',
   'Staff Policies \u2014 Dress code, tips, manager authority',
   'Payment & Pricing \u2014 UPI, PhonePe, Google Pay, gift cards, discounts',
   'Delivery & Takeout \u2014 Swiggy, Zomato, 5-km radius, \u20b999 fee',
   'Health & Safety \u2014 A-grade FSSAI rating, food safety training'])

H('12.2 Menu Categories (60+ Items)', 2)
add_tbl(['Category', 'Items', 'Price Range'], [
    ['Appetizers', '8 items (Bruschetta, Calamari, Garlic Bread, Soup, etc.)', '\u20b9499 \u2013 \u20b91,499'],
    ['Pasta & Risotto', '9 items (Truffle Risotto, Carbonara, Lasagna, Gnocchi, etc.)', '\u20b91,099 \u2013 \u20b92,399'],
    ['Pizza', '8 items (Margherita, Diavola, BBQ Chicken, Truffle, Calzone)', '\u20b91,249 \u2013 \u20b91,799'],
    ['Seafood', '6 items (Branzino, Salmon, Octopus, Prawns, Fish & Chips)', '\u20b91,799 \u2013 \u20b92,599'],
    ['Indo-Italian Fusion', '8 items (Paneer Tikka Pizza, Butter Chicken Pasta, etc.)', '\u20b9999 \u2013 \u20b92,399'],
    ['Desserts', '8 items (Tiramisu, Lava Cake, Gulab Jamun Tiramisu, etc.)', '\u20b9549 \u2013 \u20b9949'],
    ['Beverages', '8 items (Espresso, Lassi, Chai Latte, Mojito, Wine)', '\u20b9249 \u2013 \u20b91,299'],
])

H('12.3 RAG Pipeline Architecture', 2)
B(['Step 1: Document Loading & Chunking \u2014 The restaurant manual is split by SECTION headers into semantic chunks.',
   'Step 2: Embedding \u2014 Each chunk is embedded into a 384-dimensional vector using sentence-transformers/all-MiniLM-L6-v2.',
   'Step 3: Vector Store (FAISS) \u2014 All chunk embeddings are stored in a FAISS IndexFlatL2 for fast similarity search.',
   'Step 4: Query Processing \u2014 User question is embedded and the top-3 most similar chunks are retrieved.',
   'Step 5: Answer Generation \u2014 The QA model (deepset/minilm-uncased-squad2) extracts an answer from the retrieved context.',
   'Step 6: Not-Found Handling \u2014 If the user asks about an unavailable item, the system responds with "not available" plus alternatives.'])
doc.add_page_break()

# ═══ 13. WEB APPLICATION DESIGN (was 10) ═══
H('13. Web Application Design')
T('The application is designed as a professional restaurant website with role-based access:')

H('Role-Based Access', 2)
add_tbl(['Role', 'Pages Accessible', 'AI Features'], [
    ['Customer', 'Home, Our Menu, Testimonials, About & Contact', 'Bella AI Chatbot (every page)'],
    ['Admin (pass: admin123)', 'All Customer pages + Sentiment Analysis + Text Generator', 'Sentiment Analysis + Text Generation + Chatbot'],
])

H('Website Pages', 2)
p = doc.add_paragraph(); r = p.add_run('Home: '); r.bold = True; p.add_run('Hero banner with restaurant name, tagline, contact. Info cards (hours, why choose us, reservations). Signature dish highlights. Customer testimonial preview. Footer.')
p = doc.add_paragraph(); r = p.add_run('Our Menu: '); r.bold = True; p.add_run('Full menu with 60+ items in card-style layout across 8 categories. Each card shows dish name, description, and INR price.')
p = doc.add_paragraph(); r = p.add_run('Testimonials: '); r.bold = True; p.add_run('Customer reviews with star ratings. Summary metrics. Review cards with author, date, and star display.')
p = doc.add_paragraph(); r = p.add_run('About & Contact: '); r.bold = True; p.add_run('Restaurant story. Contact cards. Working reservation form. Delivery info (Swiggy, Zomato).')
p = doc.add_paragraph(); r = p.add_run('Sentiment Analysis (Admin): '); r.bold = True; p.add_run('AI-powered review analysis. Sample buttons. Star rating + chart + model toggle.')
p = doc.add_paragraph(); r = p.add_run('Menu Text Generator (Admin): '); r.bold = True; p.add_run('GPT-2 powered. 3 templates. Adjustable parameters. Generates 3 options.')

# ═══ 14. BELLA CHATBOT (was 11) ═══
H('14. Bella \u2014 AI Chatbot Features (29 Handlers)')
T('Bella is the centerpiece of our customer experience. She handles 29 types of conversations:')

H('Conversation Handlers (29 total)', 2)
add_tbl(['#', 'Category', 'Example'], [
    ['1', 'Greetings', 'Hi, Hello, Namaste, Good morning'],
    ['2', 'How are you', "How are you, What's up, Wassup"],
    ['3', 'Thanks/Acknowledgements', 'Thanks, Great, Ok, Cool, Got it'],
    ['4', 'Goodbye', 'Bye, See you, Take care'],
    ['5', 'Identity', 'Who are you, What can you do, Help'],
    ['6', 'Compliments', "You're awesome, Good job"],
    ['7', 'Jokes', 'Tell me a joke (food-themed!)'],
    ['8', 'Location/Address', 'Where are you located'],
    ['9', 'Opening Hours', 'What are your timings'],
    ['10', 'Contact Info', 'Phone number, Website'],
    ['11', 'Reservations', 'How to book a table'],
    ['12', 'Delivery', 'Swiggy, Zomato, delivery fee'],
    ['13', 'Payment Methods', 'UPI, credit card, gift cards'],
    ['14', 'Loyalty Program', 'Rewards, points, birthday'],
    ['15', 'Recommendations', 'Best dish, must try, worth it'],
    ['16', 'Pricing/Budget', 'How much, price range, expensive'],
    ['17', 'Parking', 'Where to park'],
    ['18', 'WiFi', 'Free WiFi available'],
    ['19', 'Kids/Family', 'Kid friendly, high chair'],
    ['20', 'Dress Code', 'What to wear'],
    ['21', 'Events/Party', 'Birthday, private dining, catering'],
    ['22', 'Vegetarian Options', 'Veg food, pure veg, meatless'],
    ['23', 'Spicy Food', 'Spice level, mild, chili'],
    ['24', 'Drinks/Alcohol', 'Wine, cocktails, mocktails'],
    ['25', 'Hygiene/Safety', 'FSSAI, clean, COVID'],
    ['26', 'Discounts/Offers', 'Happy hour, deals, promo'],
    ['27', 'Allergies', 'Gluten, nut allergy, halal'],
    ['28', 'Chef Info', 'Who cooks, Chef Marco'],
    ['29', 'Seating/Capacity', 'How many seats, outdoor patio'],
])
T('')
T('For any question not matched by these handlers, Bella uses the RAG pipeline to search the knowledge base and extract an answer.')
doc.add_page_break()

# ═══ 15. SCREENSHOTS (was 12) ═══
H('15. Application Screenshots')
T('(Insert screenshots for each section below)')
screenshots = [
    '1. Home Page \u2014 Hero banner, info cards, signature dishes',
    '2. Home Page \u2014 Customer testimonials and footer',
    '3. Our Menu \u2014 Appetizers, Pasta, Pizza cards with prices',
    '4. Our Menu \u2014 Indo-Italian Fusion, Desserts, Beverages',
    '5. Our Menu \u2014 Dietary accommodations section',
    '6. Testimonials \u2014 Review cards with star ratings',
    '7. About & Contact \u2014 Story, contact cards, reservation form',
    '8. Bella Chatbot \u2014 Greeting conversation',
    '9. Bella Chatbot \u2014 Menu query response',
    '10. Bella Chatbot \u2014 "Chicken biryani" not-available response',
    '11. Bella Chatbot \u2014 Delivery information response',
    '12. Bella Chatbot \u2014 Recommendation / "Is it worth it" response',
    '13. Sentiment Analysis \u2014 Positive review (5 stars)',
    '14. Sentiment Analysis \u2014 Negative review (1 star) with chart',
    '15. Text Generation \u2014 Generated menu descriptions',
    '16. Sidebar \u2014 Role selection, navigation, Bella avatar',
]
for s in screenshots:
    doc.add_paragraph(s, style='List Bullet')
    T('[Screenshot placeholder]')
    T('')
doc.add_page_break()

# ═══ 16. GROUP CONTRIBUTIONS (was 13) ═══
H('16. Group Member Contributions')
add_tbl(['Member Name', 'Roll Number', 'Contribution', '%'], [
    ['<Member 1>', '<Roll No>', 'Sentiment Analysis, Fine-Tuning, Documentation', '25%'],
    ['<Member 2>', '<Roll No>', 'Text Generation, Web Design (Home, Menu pages)', '25%'],
    ['<Member 3>', '<Roll No>', 'RAG Chatbot (Bella), Knowledge Base, 29 Handlers', '25%'],
    ['<Member 4>', '<Roll No>', 'Testing, About/Contact page, Video Demo', '25%'],
])
T('')
T('Note: All members contributed to brainstorming, integration testing, and final review.')

# ═══ 17. CONCLUSION (was 14) ═══
H('17. Conclusion')
T('This project successfully demonstrates an end-to-end AI-powered restaurant management system that addresses real-world challenges in the restaurant domain using Natural Language Processing. The key achievements are:')
B(['Three cohesive NLP sub-tasks (Sentiment Analysis, Text Generation, RAG-based QA) unified under the restaurant management domain.',
   'Fine-tuned DistilBERT on 5,000 Yelp restaurant reviews for domain-specific sentiment classification.',
   'Implemented RAG with FAISS vector store and extractive QA over a comprehensive restaurant knowledge base.',
   'Built 29 chitchat conversation handlers for Bella covering greetings, FAQs, recommendations, and more.',
   'Developed a professional, interactive web application with role-based access and animated AI chatbot.',
   'All 5 models are open-source HuggingFace SLMs running locally on CPU \u2014 no API keys, no cloud costs.',
   'Detailed documentation of domain context, NLP techniques, model selection, HuggingFace usage, and interactivity.',
   'The system is fully demonstrable and interactive via Streamlit.'])
T('')
T('The project demonstrates practical application of NLP in a real-world business context, combining multiple AI techniques into a cohesive, user-friendly system.')

# Save
out = os.path.join(os.path.dirname(__file__), 'Project_Report_v2.docx')
doc.save(out)
print(f'Saved: {out}')
