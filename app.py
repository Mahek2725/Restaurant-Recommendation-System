import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Restaurant Recommendation System",
    page_icon="🍽️",
    layout="wide"
)

st.title("🍽️ Restaurant Recommendation System")
st.write("Find the best restaurants based on cuisine and price range.")

@st.cache_data
def load_data():
    df = pd.read_csv("Dataset.csv")

    df = df.dropna(subset=["Cuisines"])

    df["processed_cuisines"] = df["Cuisines"].apply(
        lambda x: " ".join(
            cuisine.strip().replace(" ", "_")
            for cuisine in x.split(",")
        )
    )

    df["processed_cuisines"] = df["processed_cuisines"].replace({
        "Kebab Turkish_Pizza D_ner": "Kebab Turkish_Pizza Doner",
        "Desserts B_rek": "Desserts Borek"
    })

    return df

df = load_data()

def recommend_restaurants(cuisines, price_range):

    recommendations = df[
        (df["processed_cuisines"].str.contains(
            cuisines,
            case=False,
            na=False
        ))
        &
        (df["Price range"] == price_range)
    ]

    recommendations = recommendations.sort_values(
        by="Aggregate rating",
        ascending=False
    )

    return recommendations[
        [
            "Restaurant Name",
            "processed_cuisines",
            "Price range",
            "Aggregate rating"
        ]
    ].head(10)

cuisine = st.text_input(
    "Enter Cuisine",
    placeholder="italian, south_indian, chinese, japanese..."
)

price_range = st.selectbox(
    "Select Price Range",
    [1, 2, 3, 4]
)

if st.button("Recommend Restaurants"):

    result = recommend_restaurants(
        cuisine,
        price_range
    )

    if not result.empty:
        st.success(f"Found {len(result)} recommendations!")
        st.dataframe(result, use_container_width=True)
    else:
        st.warning("No matching restaurants found.")