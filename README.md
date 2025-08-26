# 🎞️ Movie Search Engine

A simple yet powerful semantic search engine for movie plots. Built using the **SentenceTransformers** model (`all-MiniLM-L6-v2`), this project lets you search movies by meaning rather than keywords, returning the most contextually relevant results.

---

## 🌟 Main Features
- **Semantic Understanding** – Handles natural language queries.  
- **Similarity Ranking** – Uses cosine similarity for accurate scoring.  
- **Straightforward API** – Plug-and-play functions for developers.  
- **Flexible Dataset** – Add your own movies easily.  

---

## 📁 File Structure
```
movie-search-assignment/
│
├── movie_search.py             # Main search script
├── movies.csv                  # Demo dataset
├── requirements.txt            # Python dependencies
├── tests/test_movie_search.py  # Unit tests
├── README.md                   # Documentation
└── venv/                       # Virtual environment (ignored in git)
```

---

## ⚙️ Setup Instructions

### Prerequisites
- Python 3.9 or higher  
- pip installed  

### Steps
```bash
# go into the project directory
cd movie-search-assignment

# create virtual environment
python3 -m venv venv
source venv/bin/activate    # macOS/Linux
venv\Scripts\activate     # Windows

# install packages
pip install -r requirements.txt
```

---

## 🚀 Usage

### Python Example
```python
from movie_search import search_movies

results = search_movies("romantic comedy in New York", top_n=2)
print(results)
```

### Command-Line Example
```bash
python movie_search.py
```
This runs a demo query to showcase functionality.

---

## 📖 Function Reference
**`search_movies(query, top_n=5)`**

- **query** (str): natural language query  
- **top_n** (int, default=5): number of top results  

**Returns:** DataFrame with:  
- `title` – Movie title  
- `plot` – Plot description  
- `similarity` – Relevance score (0–1)  

---

## 🧪 Running Tests
```bash
python -m unittest tests/test_movie_search.py -v
```

Checks include:  
- Correct DataFrame format  
- Proper number of results  
- Scores within 0–1  
- Query relevance  

---

## 📊 Example Output
```
Search: "romantic comedy in New York"

              title                                               plot  similarity
0  Romance in Paris  A couple falls in love in Paris under romant...    0.712421
1         Spy Movie  A spy navigates intrigue in Paris to stop a t...    0.411004
2      Action Flick  A high-octane chase through New York with exp...    0.256777
```

---

## 🛠️ How It Works
1. Load dataset (`movies.csv`)  
2. Encode movie plots with SentenceTransformers  
3. Encode user query  
4. Compute cosine similarity  
5. Return ranked list  

---

## 📦 Dependencies
- sentence-transformers  
- pandas  
- scikit-learn  
- numpy  

---

## 🎬 Dataset
Demo dataset includes:
- **Spy Movie** – Spy thriller set in Paris  
- **Romance in Paris** – Romantic story set in Paris  
- **Action Flick** – High-speed New York chase  

You can extend it with your own movies.

---

## ⚡ Performance
- Lightweight and fast inference  
- Good semantic accuracy  
- Local deployment ready  

---

## 🤝 Contribution
You can:  
- Expand dataset  
- Test with larger models  
- Try different similarity metrics  

---

## 📜 License
Educational project developed as part of an **AI Systems Development assignment**.
