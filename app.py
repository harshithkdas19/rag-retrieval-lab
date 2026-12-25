from pathlib import Path
import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def evaluate(df, weight):
    similarity = 0
    for analyzer, span, factor in [("word", (1, 2), 1-weight), ("char_wb", (3, 5), weight)]:
        vectorizer = TfidfVectorizer(analyzer=analyzer, ngram_range=span, stop_words="english" if analyzer=="word" else None)
        corpus = vectorizer.fit_transform(df.document)
        similarity += factor * cosine_similarity(vectorizer.transform(df.question), corpus)
    rows = []
    for i, scores in enumerate(similarity):
        order = scores.argsort()[::-1]
        rank = int((scores >= scores[i]).sum()) if scores[i] > 0 else None
        rows.append(dict(question=df.question.iloc[i], expected=df.document.iloc[i],
                         retrieved=df.document.iloc[order[0]] if scores.max() else "No match",
                         rank=rank, reciprocal_rank=1/rank if rank else 0))
    return pd.DataFrame(rows)

def main():
    st.set_page_config(page_title="Retrieval lab", layout="wide")
    st.caption("RAG EVALUATION   /   LOCAL SEARCH")
    st.title("Which queries miss the right document?")
    st.write("Each row pairs one question with its unique relevant passage. Edit the examples to test new vocabulary or spelling errors.")
    source = st.file_uploader("Optional CSV with question and document columns", type="csv")
    df = pd.read_csv(source if source else Path(__file__).with_name("cases.csv"))
    df = st.data_editor(df, num_rows="dynamic", hide_index=True)
    if not {"question","document"} <= set(df) or not 2 <= len(df) <= 500 or df.document.duplicated().any() or df.isna().any().any():
        st.warning("Provide 2–500 complete pairs with distinct documents.")
        return
    weight = st.slider("Character similarity weight", 0., 1., .5, .05)
    try:
        base, mix = [evaluate(df, w) for w in (0, weight)]
    except ValueError:
        st.warning("Include searchable words in the passages.")
        return
    for col, name, metric in zip(st.columns(3), ["Hit @ 1", "Hit @ 3", "MRR"],
                                 [lambda d: d["rank"].eq(1).mean(), lambda d: d["rank"].le(3).mean(), lambda d: d.reciprocal_rank.mean()]):
        col.metric(name, f"{metric(mix):.3f}", f"{metric(mix)-metric(base):+.3f} vs word only")
    st.caption("MRR averages inverse ranks. Zero overlap scores zero. Ties use the worst tied rank. The sample is synthetic and for diagnosis only.")
    mix["word_rank"] = base["rank"]
    st.dataframe(mix.sort_values("reciprocal_rank"), hide_index=True)
    st.download_button("Export comparison", mix.to_csv(index=False), "evaluation.csv")

if __name__ == "__main__":
    main()
