import streamlit as st
import pandas as pd
import plotly.express as px

#
# PAGE SETTINGS
#
st.set_page_config(page_icon= ":wave:", page_title="Welcome Survey Dashboard", layout="wide", initial_sidebar_state="auto")

st.header(":grey[_Data Analysis of a_ Welcome Survey _results_]", divider="rainbow")

#
# LOAD DATA
#
df = pd.read_csv("35__welcome_survey_cleaned_v1.csv", sep=";")
pd.options.display.max_columns = None

# --- kod przygotowujący dane ---
df.fillna("unknown", inplace=True)
df["edu_level"].replace({"Podstawowe": "Primary", "Średnie": "Secondary", "Wyższe": "Higher"}, inplace=True)
df = df.rename(columns={
    "age": "Age",
    "edu_level": "Education level",
    "fav_animals": "Favourite animal",
    "fav_place": "Favourite place",
    "gender": "Gender",
    "industry": "Industry",
    "sweet_or_salty": "Sweet or salty",
    "years_of_experience": "Years of experience",

    "hobby_art": "Hobby: Art",
    "hobby_books": "Hobby: Books",
    "hobby_movies": "Hobby: Movies",
    "hobby_other": "Hobby: Other",
    "hobby_sport": "Hobby: Sport",
    "hobby_video_games": "Hobby: Video games",

    "learning_pref_books": "Learning: Books",
    "learning_pref_chatgpt": "Learning: ChatGPT",
    "learning_pref_offline_courses": "Learning: Offline courses",
    "learning_pref_online_courses": "Learning: Online courses",
    "learning_pref_personal_projects": "Learning: Personal projects",
    "learning_pref_teaching": "Learning: Teaching",
    "learning_pref_teamwork": "Learning: Teamwork",
    "learning_pref_workshops": "Learning: Workshops",

    "motivation_career": "Motivation: Career",
    "motivation_challenges": "Motivation: Challenges",
    "motivation_creativity_and_innovation": "Motivation: Creativity & innovation",
    "motivation_money_and_job": "Motivation: Money & job",
    "motivation_personal_growth": "Motivation: Personal growth",
    "motivation_remote": "Motivation: Remote work",
})

#
# SIDEBAR
#
with st.sidebar:
    st.title("Welcome Survey by section")
    kategoria = st.radio(
        "Select",
        ["Basic data",
         "Education & Work experience",
         "Learning preferences & Motivation",
         "Hobbies & Personal preferences",
        ],
    )
    if kategoria == "Basic data":
        st.write(f"Selected: :blue[{kategoria}]")

    if kategoria == "Education & Work experience":
        st.write(f"Selected: :blue[{kategoria}]")
    
    if kategoria == "Learning preferences & Motivation":
        st.write(f"Selected: :blue[{kategoria}]")

    if kategoria == "Hobbies & Personal preferences":
        st.write(f"Selected: :blue[{kategoria}]")

#
# MAIN SCREEN
#
# --- BASIC DATA --------------------------
if kategoria == "Basic data":
    st.header(":bar_chart: :rainbow[Basic information]")

    st.metric("Total Number of :blue[**Participants**]", value=len(df), label_visibility="visible", border=True)

    st.text("where:")
    col1, col2 = st.columns(2)
    col1.metric("Number of :blue[**Male**]", value=len(df[df['Gender']=="Male"]), border=True)
    col2.metric("Number of :blue[**Female**]", value=len(df[df['Gender']=="Female"]), border=True)
    
    st.subheader(":orange[GENDER] distribution", divider="blue")
    # --- kod przygotowujący dane ---
    data = df['Gender'].value_counts().unique()
    labels = ['Male', 'Female', 'unknown']
    gender_colors = {
            'Male': '#1f77b4',     # Niebieski
            'Female': '#e377c2',   # Różowy
            'unknown': "#C5C5C5"   # Szary
        }
    # --- diagram ---
    fig = px.pie(
        values=data,
        names=labels,
        hover_name=labels,
        color=labels,
        color_discrete_map=gender_colors,
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # --- Key Insights ---
    st.success("""
    > ##### :orange[:bulb: **Key Insights:**] \n>  ##### *Nearly :blue[76%] of the **Welcome Survey**'s participants identified as :blue[Male].*
    """)

    st.subheader(":orange[AGE] distribution", divider="blue")
    # --- single select ---
    gender = st.radio("Choose an option:", ["ALL", "MALE", "FEMALE"])
    # --- diagram ---
    if gender == "ALL":
        fig = px.histogram(
            df,
            x="Age",
            color='Gender',
            color_discrete_map=gender_colors,
            width=600,
            height=400,
        )
        st.plotly_chart(fig, use_container_width=True, on_select='rerun')
    if gender == "MALE":
        fig = px.histogram(
            df[df['Gender']=="Male"],
            x="Age",
            # title="",
            color='Gender',
            color_discrete_map=gender_colors,
            width=600,
            height=400,
        )
        st.plotly_chart(fig, use_container_width=True, on_select='rerun')
    if gender == "FEMALE":
        fig = px.histogram(
            df[df['Gender']=="Female"],
            x="Age",
            # title="",
            color='Gender',
            color_discrete_map=gender_colors,
            width=600,
            height=400,
        )
        st.plotly_chart(fig, use_container_width=True, on_select='rerun')
    
    # --- Key Insights ---
    st.success("""
    > ##### :orange[:bulb: **Key Insights:**] \n> ##### *Regardless of gender, the largest group of study participants consisted of people aged :blue[35-44].* \n> ##### *The second-largest group comprised individuals aged :blue[45–54].*
    """)

    st.subheader(":orange[Database sample]", divider="blue")
    with st.expander(":red[**10 random lines**]", icon=":material/ifl:"):
        x = min(10, len(df))
        st.dataframe(
            df.sample(x), 
            use_container_width=True, 
            hide_index=True,
        )

# --- EDUCATION & WORK EXPERIENCE --------------------------
elif kategoria == "Education & Work experience":
    st.header(":mortar_board: :rainbow[Education] :blue[&] :rainbow[Work experience]")

    st.subheader(":orange[EDUCATIONAL BACKGROUND]", divider="blue")
    # --- multiselect options ---
    col1, col2 = st.columns(2)
    with col1:
        gender_filter = st.multiselect(
            "Gender:",
            options=sorted(df['Gender'].dropna().unique()),
            default=sorted(df['Gender'].dropna().unique()),
            label_visibility="visible")    
    with col2:
        age_filter = st.multiselect(
            "Age group:", 
            options=sorted(df['Age'].dropna().unique()),
            default=sorted(df['Age'].dropna().unique()),
            label_visibility="visible")    
    # --- kod przygotowujący dane ---
    filtered_df = df[
        (df['Age'].isin(age_filter)) &
        (df['Gender'].isin(gender_filter))
    ]
    st.write(f"###### Showing :orange[**{len(filtered_df)}**] :orange[{gender_filter}] out of **{len(df)}** participants, within selected age group:")

    edu_counts = filtered_df['Education level'].value_counts().reset_index()
    edu_counts.columns = ["Education", "count"]
    # --- diagram ---
    fig1 = px.pie(
        edu_counts,
        names="Education",
        values="count",
        color="Education",
        color_discrete_map={
            'Higher': "#16BAC8D2",
            'Secondary': "#f9c398",
            'Primary': "#74E17D"
        },
    )
    st.plotly_chart(fig1, use_container_width=True)
    
    tab1, tab2 = st.tabs([":blue[**Education level by**] GENDER", "AGE GROUP"])
    with tab1:
        def generate_bar_plot1(df, gender_filter):
            edu_counts = pd.DataFrame()
            if type(gender_filter) == list:
                for gender in gender_filter:
                    temp_df = df[df['Gender']==gender]["Education level"].rename({"Podstawowe": "Primary", "Średnie": "Secondary", "Wyższe": "Higher"}).value_counts().reset_index()
                    temp_df.columns = ["Education level", "Number of participants"]
                    temp_df['Gender'] = gender
                    edu_counts = pd.concat([edu_counts, temp_df])
            gender_colors = {
                'Male': '#1f77b4',     # Niebieski
                'Female': '#e377c2',   # Różowy
                'unknown': "#C5C5C5"   # Szary
                }
            fig2 = px.bar(
                edu_counts,
                x="Number of participants",
                y="Education level",
                color="Gender",
                color_discrete_map=gender_colors,
                # title="Education level",
                width=600,
                height=400,
            )
            st.plotly_chart(fig2, use_container_width=True)
        # --- diagram ---
        gender_filter = ["Male", "Female", "unknown"]
        generate_bar_plot1(df, gender_filter)

    with tab2:
        def generate_bar_plot2(df, age_filter):
            edu_counts = pd.DataFrame()
            if type(age_filter) == list:
                for age in age_filter:
                    temp_df = df[df['Age']==age]["Education level"].rename({"Podstawowe": "Primary", "Średnie": "Secondary", "Wyższe": "Higher"}).value_counts().reset_index()
                    temp_df.columns = ["Education level", "count"]
                    temp_df['Age'] = age
                    edu_counts = pd.concat([edu_counts, temp_df])
            fig3 = px.bar(
                edu_counts,
                x="count",
                y="Education level",
                color="Age",
                # title="Education level",
                width=600,
                height=400,
            )
            st.plotly_chart(fig3, use_container_width=True)
        # --- diagram ---
        age_filter = ["unknown", ">=65", "55-64", "45-54", "35-44", "25-34", "18-24", "<18"]
        generate_bar_plot2(df, age_filter)

    # --- Key Insights ---
    st.success("""
    > ##### :orange[:bulb: **Key Insights:**] \n> ##### *Almost :blue[79%] of the participants hold a :blue[Higher education] degree. For :blue[women], this figure is as high as :blue[84.4%].*
    """)

    st.subheader(":orange[INDUSTRY BACKGROUND]", divider="blue")

    st.metric("Total number of :blue[**Industries**]", value=len(df["Industry"].dropna().unique()), label_visibility="visible", border=True)

    data_ind = df['Industry'].value_counts().head(16)
    st.write(f"###### Showing :orange[**{len(data_ind)}**] most popular choices:")
    # --- diagram ---
    fig = px.pie(data_frame=data_ind, values='Industry', names=data_ind.index)
    fig.update_traces(
        textinfo='label',
        hovertemplate="industry=%{label}<br>number of participants=%{value}<br>percent=%{percent:.1%}<extra></extra>")
    st.plotly_chart(fig)

    # --- Key Insights ---
    st.success("""
    > ##### :orange[:bulb: **Key Insights:**] \n> ##### *Out of :blue[16] most popular industries, the largest group consists of people from the :blue[IT] industry (around :blue[24%]).* \n> ##### *:blue[20] people did not specify a sector.*
    """)

    st.subheader(":orange[YEARS OF EXPERIENCE]", divider="blue")

    data_yoe = df['Years of experience'].value_counts()
    # --- diagram ---
    fig = px.pie(data_yoe, values='Years of experience', names=data_yoe.index, hole=0.45)
    fig.update_traces(
        hovertemplate="years of experience=%{label}<br>count=%{value}<extra></extra>")
    st.plotly_chart(fig)

    # --- Key Insights ---
    st.success("""
    > ##### :orange[:bulb: **Key Insights:**] \n> ##### *Almost half of the participants (:blue[46.4%]) have :blue[over 16 years] of professional experience.*
    """)

# --- LEARNING PREFERENCES & MOTIVATION --------------------------
elif kategoria == "Learning preferences & Motivation":
    st.header(":books: :rainbow[Learning preferences] :blue[&] :rainbow[Motivation]")

    st.subheader(":orange[LEARNING PREFERENCES]", divider="blue")
    # --- kod przygotowujący dane ---
    data_learning = df[[
        "Age", 
        "Gender",
        "Learning: Books",
        "Learning: ChatGPT",
        "Learning: Offline courses",
        "Learning: Online courses",
        "Learning: Personal projects",
        "Learning: Teaching",
        "Learning: Teamwork",
        "Learning: Workshops"
        ]]
    data_learning = data_learning.rename(columns={
        "Learning: Books": "Books",
        "Learning: ChatGPT": "ChatGPT",
        "Learning: Offline courses": "Offline courses",
        "Learning: Online courses": "Online courses",
        "Learning: Personal projects": "Personal projects",
        "Learning: Teaching": "Teaching",
        "Learning: Teamwork": "Teamwork",
        "Learning: Workshops": "Workshops"
    })
    learning_cols = [
        "Books",
        "ChatGPT",
        "Offline courses",
        "Online courses",
        "Personal projects",
        "Teaching",
        "Teamwork",
        "Workshops"
        ]
    learning_summary = data_learning[learning_cols].sum().sort_values(ascending=True)
    # --- diagram ---
    fig = px.bar(
        x=learning_summary.values,
        y=learning_summary.index,
        # orientation="h",
        color=learning_summary.index,
        # title="Learning preferences",
        labels={"x": "Number of participants", "y": "Learning preference"},
        text_auto=True,
    )
    fig.update_layout(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    # --- Key Insights ---
    st.success("""
    > ##### :orange[:bulb: **Key Insights:**] \n> ##### *Almost all participants (:blue[131] out of 140) identified :blue[Online courses] as one of their preferred learning methods.* \n> ##### *:blue[Half] also listed: :blue[Personal projects], :blue[Workshops] and :blue[Books].* \n> ##### *:blue[Teamwork] proved to be an equally popular way of acquiring knowledge (cited by :blue[61] out of 140 participants).* \n> ##### *:blue[Offline courses], :blue[Teaching] and :blue[ChatGPT] were the least appealing options (selected by only :blue[a few] individuals).*
    """)

    st.subheader(":orange[MOTIVATION PROFILE]", divider="blue")
    # --- kod przygotowujący dane ---
    data_motivation = df[[
        "Age", 
        "Gender",
        "Motivation: Career",
        "Motivation: Challenges",
        "Motivation: Creativity & innovation",
        "Motivation: Money & job",
        "Motivation: Personal growth",
        "Motivation: Remote work",
        ]]
    data_motivation = data_motivation.rename(columns={
        "Motivation: Career": "Career",
        "Motivation: Challenges": "Challenges",
        "Motivation: Creativity & innovation": "Creativity & innovation",
        "Motivation: Money & job": "Money & job",
        "Motivation: Personal growth": "Personal growth",
        "Motivation: Remote work": "Remote work",
    })
    motivation_cols = [
        "Career",
        "Challenges",
        "Creativity & innovation",
        "Money & job",
        "Personal growth",
        "Remote work",
        ]
    motivation_summary = data_motivation[motivation_cols].sum().sort_values(ascending=False)
    # --- diagram ---
    fig = px.pie(
        motivation_summary,
        names=motivation_summary.index,
        values=motivation_summary.values,
    )
    fig.update_traces(
        textinfo='label',
        hovertemplate="Motivation=%{label}<br>Number of participants=%{value}<br>percent=%{percent:.1%}<extra></extra>")
    st.plotly_chart(fig, use_container_width=True)

    # --- Key Insights ---
    st.success("""
    > ##### :orange[:bulb: **Key Insights:**] \n> ##### *:blue[120] participants identified :blue[Personal growth] as a motivating factor.* \n> ##### *:blue[105] people cited :blue[Challenges], while :blue[Money & job] proved to be important motivators for approximately :blue[22%] of the participants.* \n> ##### *:blue[Career], :blue[Creativity & innovation] and :blue[Remote work] appear to be of lesser importance within the motivational profile under study.*
    """)


# --- HOBBIES & PERSONAL PREFERENCES --------------------------
elif kategoria == "Hobbies & Personal preferences":
    st.header(":star: :rainbow[Hobbies] :blue[&] :rainbow[Personal preferences]")

    tab1, tab2, tab3, tab4 = st.tabs(["HOBBIES DISTRIBUTION", "FAVOURITE ANIMAL", "FAVOURITE PLACE", "PREFERRED FLAVOR"])
    gender_colors = {
        'Male': '#1f77b4',     # Niebieski
        'Female': '#e377c2',   # Różowy
        'unknown': "#C5C5C5"   # Szary
        }
    with tab1:
        st.subheader(":orange[HOBBIES DISTRIBUTION]", divider="blue")
        # --- kod przygotowujący dane ---
        data_hobby = df[[
            "Age",
            "Gender",
            "Hobby: Art",
            "Hobby: Books",
            "Hobby: Movies",
            "Hobby: Other",
            "Hobby: Sport",
            "Hobby: Video games"
            ]]
        data_hobby = data_hobby.rename(columns={
            "Age": "Age",
            "Gender": "Gender",
            "Hobby: Art": "Art",
            "Hobby: Books": "Books",
            "Hobby: Movies": "Movies",
            "Hobby: Other": "Other",
            "Hobby: Sport": "Sport",
            "Hobby: Video games": "Video games"
            })
        hobby_cols = [
            "Art",
            "Books",
            "Movies",
            "Sport",
            "Video games",
            "Other"
        ]
        # --- filtry streamlit ---
        col1, col2 = st.columns(2)
        with col1:
            gender_filter = st.multiselect(
                "Gender:",
                options=sorted(df['Gender'].dropna().unique()),
                default=sorted(df['Gender'].dropna().unique()),
                label_visibility="visible")    
        with col2:
            age_filter = st.multiselect(
                "Age group:", 
                options=sorted(df['Age'].dropna().unique()),
                default=sorted(df['Age'].dropna().unique()),
                label_visibility="visible")    
        # --- filtrujemy cały zbiór danych na podstawie wybranych filtrów ---
        filtered_data_hobby = data_hobby[
        (data_hobby['Age'].isin(age_filter)) & 
        (data_hobby['Gender'].isin(gender_filter))        
        ]
        st.write(f"###### Showing :orange[**{len(filtered_data_hobby)}**] :orange[{gender_filter}] out of **{len(data_hobby)}** participants, within selected age group:")

        # --- PRZEKSZTAŁCENIE DANYCH DO FORMATU DŁUGIEGO (MELT) ---
        # --- Zamieniamy kolumny z hobby na dwa wiersze: "Hobby" (nazwa) i "Response" (1 lub 0) ---
        df_melted = filtered_data_hobby.melt(
            id_vars=['Age', 'Gender'], 
            value_vars=hobby_cols, 
            var_name='Hobby', 
            value_name='Response'
        )
        # --- Filtrujemy, zostawiając TYLKO wiersze, gdzie Response == 1 (czyli płeć odpowiedziała "Tak") ---
        df_only_yes = df_melted[df_melted['Response'] == 1]
        # --- Agregujemy dane: zliczamy ile osób danej płci ma konkretne hobby ---
        hobby_gender_counts = df_only_yes.groupby(['Hobby', 'Gender']).size().reset_index(name='Number of participants')

        # --- GENEROWANIE POŁĄCZONEGO WYKRESU SŁUPKOWEGO ---
        # --- Używamy px.bar z parametrem color='Gender' oraz barmode='group' (słupki obok siebie) ---
        # --- Możesz też zmienić barmode='stack', aby słupki były skumulowane jeden na drugim ---
        fig_all = px.bar(
            hobby_gender_counts,
            x='Hobby',
            y='Number of participants',
            color='Gender',
            # title="Distribution of all hobbies by gender",
            barmode='stack', 
            # labels={'Number of participants': 'Number of participants', 'Hobby': 'Zainteresowania'},
            color_discrete_map=gender_colors,
        )
        # --- Włączenie etykiet tekstowych (wartości) nad słupkami ---
        fig_all.update_traces(texttemplate='%{y}', textposition='outside')
        fig_all.update_traces(showlegend=False, selector=dict(name='unknown'))
        # --- Opcjonalne sortowanie słupków wg ustalonej wcześniej kolejności kolumn ---
        fig_all.update_layout(
            xaxis={
                'categoryorder': 'array',
                'categoryarray': hobby_cols  # Słupki ułożą się dokładnie tak: Art, Books, Movies...
            })
        # --- Wyświetlenie wykresu w Streamlit ---
        st.plotly_chart(fig_all, use_container_width=True, on_select='rerun')

        # --- ROZWIJALNA LISTA (SELECTBOX) ---
        # Użytkownik wybiera dla którego hobby chce zobaczyć pełny wykres kołowy
        selected_pie_hobby = st.selectbox(f"**Select a hobby for a detailed :orange[response structure (Yes/No)], based on criteria defined above:**",
            options=hobby_cols
        )
        # --- Kopiujemy dane dla wybranego hobby, aby ich nie uszkodzić ---
        df_hobby_detailed = filtered_data_hobby[['Gender', selected_pie_hobby]].copy()
        # --- Mapujemy wartości 1 i 0 na czytelne "Tak" / "Nie" ---
        df_hobby_detailed['Decyzja'] = df_hobby_detailed[selected_pie_hobby].apply(
            lambda x: 'Yes' if x in [1, selected_pie_hobby] and x != 0 and x != '' else 'No'
        )
        # --- Tworzymy nową kolumnę łączącą Płeć i Decyzję, np. "Female - Tak" ---
        df_hobby_detailed['Grupa'] = df_hobby_detailed['Gender'] + " - " + df_hobby_detailed['Decyzja']
        # --- Zliczamy wystąpienia każdej grupy ---
        pie_detailed_data = df_hobby_detailed['Grupa'].value_counts().reset_index()
        pie_detailed_data.columns = ['Gender', 'Number of participants']

        # --- SORTOWANIE: Najpierw Płeć, potem Tak/Nie ---
        # --- Definiujemy pożądaną kolejność w słowniku (indeksy określają wagę/priorytet) ---
        kolejnosc_sortowania = {
            'Female - Yes': 1,
            'Female - No': 2,
            'Male - Yes': 3,
            'Male - No': 4,
            'unknown - Yes': 5,
            'unknown - No': 6
        }
        # --- Mapujemy wagę do nowej kolumny pomocniczej i sortujemy po niej dane ---
        pie_detailed_data['Sort_Order'] = pie_detailed_data['Gender'].map(kolejnosc_sortowania)
        pie_detailed_data = pie_detailed_data.sort_values(by='Sort_Order').drop(columns=['Sort_Order'])

        # --- Jeśli nikt nie ma wybranego hobby, wyświetlamy komunikat zamiast pustego wykresu ---
        if pie_detailed_data['Number of participants'].sum() == 0:
            st.info(f"No participants declaring the hobby: :blue[**{selected_pie_hobby}**] for the selected filters.")
        else:
        # --- Paleta kolorów (ciemniejszy = Tak, jaśniejszy = Nie) ---
            kolory_grup = {
                'Female - Yes': '#e377c2',   
                'Female - No': '#f7b6d2',   
                'Male - Yes': '#1f77b4',     
                'Male - No': '#aec7e8',     
                'unknown - Yes': '#7f7f7f',  
                'unknown - No': '#c7c7c7'   
            }
            fig_pie_detailed = px.pie(
                pie_detailed_data,
                names='Gender',
                values='Number of participants',
                # title=f"Detailed response structure (Yes/No) for the selected hobby: {selected_pie_hobby}",
                color='Gender',
                color_discrete_map=kolory_grup
            )
        # --- Wymuszenie zachowania kolejności z DataFrame na wykresie ---
            fig_pie_detailed.update_traces(
                textinfo='percent+label',
                sort=False  # Blokujemy automatyczne sortowanie Plotly od największego kawałka
            )
        # --- Wyświetlenie wykresu w Streamlit ---
            st.plotly_chart(fig_pie_detailed, use_container_width=True, on_select='rerun')

        # --- Key Insights ---
        st.success("""
        > ##### :orange[:bulb: **Key Insights:**] \n> ##### *:blue[Books], :blue[Movies], and :blue[Sport] proved to be :blue[the most popular pastimes] for nearly :blue[half] of the study participants.* \n> ##### *:blue[Books] and :blue[Movies] were more appealing to :blue[Women] (chosen by :blue[65%] ​​and :blue[nearly 60%] of women, respectively) than to :blue[Men] (:blue[41.5%] and :blue[46%]).* \n> ##### *In contrast, :blue[Sport] was chosen by only :blue[25%] of :blue[Females] compared to nearly :blue[54%] of :blue[Males].* \n> ##### *:blue[Video games] were selected by :blue[32%] of :blue[Men] and only :blue[one Woman].* \n> ##### *A comparable percentage of :blue[Women] (:blue[12.5%]) and :blue[Men] (:blue[13%]) indicated an interest in :blue[Art].* \n> ##### *Additionally, :blue[37] respondents listed :blue[Other] hobbies.*
        """)

    with tab2:
        st.subheader(":orange[FAVOURITE ANIMAL]", divider="blue")
        # --- kod przygotowujący dane ---
        df["Favourite animal"].replace({"Psy": "Dogs", "Koty": "Cats", "Koty i Psy": "Cats and Dogs", "Brak ulubionych": "No favourite", "Inne": "Other"}, inplace=True)
        animal_counts = df["Favourite animal"].value_counts().reset_index()
        animal_counts.columns = ["Favourite animal", "Number of participants"]
        # --- diagram ---
        col1, col2 = st.columns(2)
        with col1:
            fig = px.bar(
                animal_counts,
                x="Number of participants",
                y="Favourite animal",
                color="Favourite animal",
                title="",
                text_auto=True,
            )
            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            fig = px.pie(
                animal_counts,
                names="Favourite animal",
                values="Number of participants"
            )
            st.plotly_chart(fig, use_container_width=True)

        st.subheader(":blue[Favourite animal] by :red[gender]")
        # --- kod przygotowujący dane ---
        animal_by_gender_counts = df[["Gender", "Favourite animal"]].value_counts().reset_index()
        animal_by_gender_counts.columns = ["Gender", "Favourite animal", "Number of participants"]
        # --- diagram ---
        fig = px.bar(
            animal_by_gender_counts,
            x="Favourite animal",
            y="Number of participants",
            color="Gender",
            color_discrete_map=gender_colors,
            barmode="group",
            text_auto=True,
        )
        fig.update_traces(showlegend=False, selector=dict(name='unknown'))
        st.plotly_chart(fig, use_container_width=True)

        # --- Key Insights ---
        st.success("""
        > ##### :orange[:bulb: **Key Insights:**] \n> ##### *More than half of the respondents (:blue[75 people]) identified :blue[Dogs] as their favorite animal, regardless of gender.* \n> ##### *:blue[Cats] were the favorite of :blue[15%] of the respondents.* \n> ##### *Another :blue[15%] selected :blue[Other], and :blue[14% do not have] a favorite animal.*
        """)

    with tab3:
        st.subheader(":orange[FAVOURITE PLACE]", divider="blue")
        # --- kod przygotowujący dane ---
        df["Favourite place"].replace({"Nad wodą": "By the water", "W górach": "In the mountains", "W lesie": "In the forest", "unknown": "unknown", "Inne": "Other"}, inplace=True)
        place_counts = df["Favourite place"].value_counts().reset_index()
        place_counts.columns = ["Favourite place", "Number of participants"]
        # --- diagram ---
        fig = px.pie(
            place_counts,
            names="Favourite place",
            values="Number of participants",
            color="Favourite place",
        )
        st.plotly_chart(fig, use_container_width=True)

        st.subheader(":blue[Favourite place] by :red[gender]")
        # --- kod przygotowujący dane ---
        place_by_gender_counts = df[["Gender", "Favourite place"]].value_counts().reset_index()
        place_by_gender_counts.columns = ["Gender", "Favourite place", "Number of participants"]
        # --- diagram ---
        fig = px.bar(
            place_by_gender_counts,
            x="Favourite place",
            y="Number of participants",
            color="Gender",
            color_discrete_map=gender_colors,
            barmode="group",
            text_auto=True,
        )
        fig.update_traces(showlegend=False, selector=dict(name='unknown'))
        st.plotly_chart(fig, use_container_width=True)

        # --- Key Insights ---
        st.success("""
        > ##### :orange[:bulb: **Key Insights:**] \n> ##### *Overall, a similar number of people identified :blue[By the water] and :blue[In the mountains] as their favorite settings (:blue[32.9%] and :blue[31.4%] of respondents, respectively).* \n> ##### *:blue[In the forest] was chosen by slightly fewer — :blue[19.3%] of respondents.* \n> ##### *This distribution mirrors the preferences of :blue[Men].* \n> ##### *:blue[Women], however, clearly preferred :blue[By the water] as their favorite setting, while :blue[In the mountains] and :blue[In the forests] ranked second.*
        """)
 
    with tab4:
        st.subheader(":orange[PREFERRED FLAVOR]", divider="blue")
        # --- kod przygotowujący dane ---
        flavor_counts = df["Sweet or salty"].value_counts().reset_index()
        flavor_counts.columns = ["Preferred flavor", "Number of participants"]
        colors = {'sweet': "#f97ad3", 'salty': "#65ac8c", 'unknown': "#bcbcbc"}
        # --- diagram ---
        fig = px.pie(
            flavor_counts,
            names="Preferred flavor",
            values="Number of participants",
            color="Preferred flavor",
            color_discrete_map=colors,
        )
        st.plotly_chart(fig, use_container_width=True)

        st.subheader(":blue[Flavor] by :red[gender]")
        # --- kod przygotowujący dane ---
        flav_by_gender_counts = df[["Gender", "Sweet or salty"]].value_counts().reset_index()
        flav_by_gender_counts.columns = ["Gender", "Preferred flavor", "Number of participants"]
        # --- diagram ---
        fig = px.bar(
            flav_by_gender_counts,
            x="Preferred flavor",
            y="Number of participants",
            color="Gender",
            color_discrete_map=gender_colors,
            barmode="group",
            text_auto=True,
        )
        fig.update_traces(showlegend=False, selector=dict(name='unknown'))
        st.plotly_chart(fig, use_container_width=True)

        # --- Key Insights ---
        st.success("""
        > ##### :orange[:bulb: **Key Insights:**] \n> ##### *The vast majority of respondents chose the :blue[sweet] taste as their favorite (:blue[55%]), while the :blue[salty] taste ranked second (:blue[nearly 38%]).* \n> ##### *When broken down by gender, this difference was more pronounced among women; nearly three times as many :blue[Females] preferred the :blue[sweet] taste over the :blue[salty] one (:blue[22] versus :blue[8], respectively).*
        """)