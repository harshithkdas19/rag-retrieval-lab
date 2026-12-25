# RAG Retrieval Lab

[**Open interactive demo**](https://harshithkdas19.github.io/rag-retrieval-lab/)

**Search.** Try the 12 synthetic support queries, then correct “invoces” to “invoices” and compare the ranks. Each question has one relevant passage. The hybrid score blends word and character cosine similarity. Spelling overlap can recover typos but cannot reliably resolve synonyms such as reimbursed and refund. Use separate labeled data before selecting weights for deployment. This evaluates retrieval only.

## Run locally

Double-click **start-local.bat** on Windows or run the following command from this folder with Python installed. Open http://127.0.0.1:8083/ and press Ctrl+C in the terminal to stop.

~~~sh
python -m http.server 8083 --bind 127.0.0.1 --directory docs
~~~

## Full Python app

Use Python 3.12 in a virtual environment. The browser demo uses saved results. The Streamlit app runs the analysis and supports CSV exports.

~~~sh
python -m pip install -r requirements.txt
python -m unittest -v
python -m streamlit run app.py --server.port 8503
~~~

Run **python build_demo.py** to refresh docs/data.js after changing inputs.

The included cases.csv contains synthetic question and passage pairs. Upload a CSV with question and document columns in the Streamlit app to try other examples.
