# =====================================================
# AIRBNB FORECASTING DASHBOARD
# DESARROLLADO POR ODALYS POZO ORBE
# =====================================================

# =====================================================
# IMPORTACIÓN DE LIBRERÍAS
# =====================================================

import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# CONFIGURACIÓN GENERAL
# =====================================================

st.set_page_config(
    page_title='Airbnb Forecasting Dashboard',
    page_icon='📊',
    layout='wide',
    initial_sidebar_state='expanded'
)

# =====================================================
# ESTILOS PERSONALIZADOS
# =====================================================

st.markdown(
    """
    <style>

    .stApp {

        background:
        linear-gradient(
            135deg,
            #020617,
            #0F172A,
            #111827
        );

    }

    section[data-testid="stSidebar"] {

        background:
        linear-gradient(
            180deg,
            #020617,
            #111827
        );

        border-right: 1px solid #1E293B;

    }

    h1, h2, h3, h4 {

        color: white !important;

        font-family: 'Segoe UI';

    }

    p, label {

        color: #CBD5E1 !important;

    }

    .stTabs [data-baseweb="tab"] {

        background-color: #111827;

        border-radius: 12px;

        padding: 12px;

        margin-right: 10px;

        color: white;

        font-weight: 600;

    }

    .stTabs [aria-selected="true"] {

        background:
        linear-gradient(
            90deg,
            #2563EB,
            #7C3AED
        );

        color: white;

    }

    div[data-testid="metric-container"] {

        background:
        linear-gradient(
            135deg,
            #111827,
            #1E293B
        );

        border-radius: 18px;

        padding: 20px;

        border: 1px solid #334155;

        box-shadow:
        0px 4px 20px rgba(0,0,0,0.4);

    }

    </style>
    """,
    unsafe_allow_html=True
)

# =====================================================
# CARGA DE DATASETS
# =====================================================

reviews = pd.read_csv(
    'dataset/reviews.csv'
)

listings = pd.read_csv(
    'dataset/listings.csv'
)

# =====================================================
# LIMPIEZA DE DATOS
# =====================================================

# PRICE

listings['price'] = (
    listings['price']
    .astype(str)
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
)

listings['price'] = pd.to_numeric(
    listings['price'],
    errors='coerce'
)

median_price = listings['price'].median()

if pd.isna(median_price):

    median_price = 100

listings['price'] = listings['price'].fillna(
    median_price
)

# REVIEWS

listings['number_of_reviews'] = pd.to_numeric(
    listings['number_of_reviews'],
    errors='coerce'
)

listings['number_of_reviews'] = (
    listings['number_of_reviews']
    .fillna(0)
)

# AVAILABILITY

listings['availability_365'] = pd.to_numeric(
    listings['availability_365'],
    errors='coerce'
)

listings['availability_365'] = (
    listings['availability_365']
    .fillna(0)
)

# DISTRITOS

if listings['neighbourhood_group'].dropna().empty:

    listings['neighbourhood_group'] = (
        listings['neighbourhood']
    )

# ELIMINAR NULOS DEL MAPA

listings = listings.dropna(
    subset=[
        'latitude',
        'longitude'
    ]
)

# =====================================================
# VARIABLES FILTROS
# =====================================================

min_price = int(
    listings['price'].min()
)

max_price = int(
    listings['price'].max()
)

lat_min = float(
    listings['latitude'].min()
)

lat_max = float(
    listings['latitude'].max()
)

lon_min = float(
    listings['longitude'].min()
)

lon_max = float(
    listings['longitude'].max()
)

# =====================================================
# HEADER
# =====================================================

st.markdown(
    """
    <h1 style='
    text-align:center;
    font-size:55px;
    color:white;
    margin-bottom:0px;
    '>

    Airbnb Forecasting Dashboard

    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div style='
    text-align:center;
    color:#94A3B8;
    font-size:22px;
    margin-bottom:40px;
    '>

    Sistema interactivo para análisis,
    visualización y forecasting de Airbnb

    </div>
    """,
    unsafe_allow_html=True
)

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title(
    'Filtros'
)

# BARRIO

selected_neighbourhood = (
    st.sidebar.selectbox(
        'Barrio',
        ['Todos'] + list(
            listings[
                'neighbourhood'
            ]
            .dropna()
            .unique()
        )
    )
)

# DISTRITO

selected_group = (
    st.sidebar.selectbox(
        'Distrito',
        ['Todos'] + list(
            listings[
                'neighbourhood_group'
            ]
            .dropna()
            .unique()
        )
    )
)

# ROOM TYPE

selected_room = (
    st.sidebar.selectbox(
        'Tipo de Habitación',
        ['Todos'] + list(
            listings[
                'room_type'
            ]
            .dropna()
            .unique()
        )
    )
)

# FILTRO PRECIO

if min_price == max_price:

    st.sidebar.info(
        f'Precio detectado: {min_price}'
    )

    selected_price = (
        min_price,
        max_price
    )

else:

    selected_price = (
        st.sidebar.slider(
            'Rango de Precio',
            min_price,
            max_price,
            (
                min_price,
                max_price
            )
        )
    )

# LATITUD

selected_lat = (
    st.sidebar.slider(
        'Latitud',
        lat_min,
        lat_max,
        (
            lat_min,
            lat_max
        )
    )
)

# LONGITUD

selected_lon = (
    st.sidebar.slider(
        'Longitud',
        lon_min,
        lon_max,
        (
            lon_min,
            lon_max
        )
    )
)

# =====================================================
# FILTROS
# =====================================================

filtered_df = listings.copy()

if selected_neighbourhood != 'Todos':

    filtered_df = filtered_df[
        filtered_df['neighbourhood']
        == selected_neighbourhood
    ]

if selected_group != 'Todos':

    filtered_df = filtered_df[
        filtered_df['neighbourhood_group']
        == selected_group
    ]

if selected_room != 'Todos':

    filtered_df = filtered_df[
        filtered_df['room_type']
        == selected_room
    ]

filtered_df = filtered_df[

    (
        filtered_df['price']
        >= selected_price[0]
    )

    &

    (
        filtered_df['price']
        <= selected_price[1]
    )

]

filtered_df = filtered_df[

    (
        filtered_df['latitude']
        >= selected_lat[0]
    )

    &

    (
        filtered_df['latitude']
        <= selected_lat[1]
    )

]

filtered_df = filtered_df[

    (
        filtered_df['longitude']
        >= selected_lon[0]
    )

    &

    (
        filtered_df['longitude']
        <= selected_lon[1]
    )

]

# =====================================================
# KPIs
# =====================================================

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        'Total Airbnb',
        filtered_df.shape[0]
    )

with col2:

    st.metric(
        'Precio Promedio',
        round(
            filtered_df['price'].mean(),
            2
        )
    )

with col3:

    st.metric(
        'Promedio Reviews',
        round(
            filtered_df[
                'number_of_reviews'
            ].mean(),
            2
        )
    )

with col4:

    st.metric(
        'Disponibilidad',
        round(
            filtered_df[
                'availability_365'
            ].mean(),
            2
        )
    )

# =====================================================
# TABS
# =====================================================

tab1, tab2, tab3, tab4 = st.tabs([

    'Dataset',

    'Analytics',

    'Mapa Interactivo',

    'Forecasting'

])

# =====================================================
# TAB DATASET
# =====================================================

with tab1:

    st.subheader(
        'Dataset Filtrado'
    )

    st.dataframe(
        filtered_df,
        width='stretch'
    )

# =====================================================
# TAB ANALYTICS
# =====================================================

with tab2:

    if filtered_df.empty:

        st.warning(
            'No existen datos para los filtros seleccionados.'
        )

    else:

        # =============================================
        # DONUT CHART
        # =============================================

        st.subheader(
            'Distribución por Tipo de Habitación'
        )

        room_data = (

            filtered_df[
                'room_type'
            ]

            .value_counts()

            .reset_index()

        )

        room_data.columns = [

            'Tipo',

            'Cantidad'

        ]

        fig_donut = px.pie(

            room_data,

            names='Tipo',

            values='Cantidad',

            hole=0.65,

            template='plotly_dark',

            color_discrete_sequence=[

                '#00F5FF',

                '#8B5CF6',

                '#F43F5E',

                '#22C55E'

            ]

        )

        fig_donut.update_layout(
            height=650
        )

        st.plotly_chart(
            fig_donut,
            width='stretch'
        )

        # =============================================
        # BUBBLE CHART
        # =============================================

        st.subheader(
            'Disponibilidad vs Reviews'
        )

        fig_bubble = px.scatter(

            filtered_df,

            x='availability_365',

            y='number_of_reviews',

            size='price',

            color='room_type',

            hover_name='name',

            template='plotly_dark',

            size_max=60,

            color_discrete_sequence=[

                '#00F5FF',

                '#8B5CF6',

                '#F43F5E'

            ]

        )

        fig_bubble.update_layout(
            height=750
        )

        st.plotly_chart(
            fig_bubble,
            width='stretch'
        )

        # =============================================
        # HEATMAP
        # =============================================

        st.subheader(
            'Heatmap de Correlación'
        )

        corr_df = filtered_df[[

            'price',

            'number_of_reviews',

            'availability_365',

            'minimum_nights'

        ]].corr()

        fig_heat = px.imshow(

            corr_df,

            text_auto=True,

            color_continuous_scale='Turbo',

            template='plotly_dark'

        )

        fig_heat.update_layout(
            height=650
        )

        st.plotly_chart(
            fig_heat,
            width='stretch'
        )

        # =============================================
        # TOP BARRIOS
        # =============================================

        st.subheader(
            'Top Barrios con Más Reviews'
        )

        top_reviews = (

            filtered_df

            .groupby('neighbourhood')[

                'number_of_reviews'

            ]

            .sum()

            .reset_index()

            .sort_values(

                by='number_of_reviews',

                ascending=False

            )

            .head(10)

        )

        fig_barrios = px.bar(

            top_reviews,

            x='neighbourhood',

            y='number_of_reviews',

            color='number_of_reviews',

            text='number_of_reviews',

            template='plotly_dark',

            color_continuous_scale='Turbo'

        )

        fig_barrios.update_layout(

            height=700,

            xaxis_title='Barrio',

            yaxis_title='Reviews'

        )

        st.plotly_chart(
            fig_barrios,
            width='stretch'
        )

# =====================================================
# TAB MAPA
# =====================================================

with tab3:

    if filtered_df.empty:

        st.warning(
            'No existen datos para mostrar en el mapa.'
        )

    else:

        st.subheader(
            'Mapa Interactivo Airbnb'
        )

        map_df = filtered_df.dropna(

            subset=[

                'latitude',

                'longitude'

            ]

        )

        fig_map = px.scatter_mapbox(

            map_df,

            lat='latitude',

            lon='longitude',

            size='number_of_reviews',

            color='price',

            hover_name='name',

            hover_data=[

                'price',

                'room_type',

                'neighbourhood'

            ],

            zoom=10,

            height=850,

            color_continuous_scale='Turbo'

        )

        fig_map.update_layout(

            mapbox_style='carto-darkmatter',

            template='plotly_dark',

            margin=dict(
                l=0,
                r=0,
                t=30,
                b=0
            )

        )

        st.plotly_chart(
            fig_map,
            width='stretch'
        )

# =====================================================
# TAB FORECASTING
# =====================================================

with tab4:

    st.subheader(
        'Resultados Forecasting'
    )

    results = pd.DataFrame({

        'Modelo': [

            'ARIMA',

            'Random Forest',

            'XGBoost'

        ],

        'RMSE': [

            11.76,

            9.57,

            9.76

        ],

        'MAE': [

            7.60,

            6.63,

            6.87

        ],

        'R2': [

            -0.21,

            0.19,

            0.16

        ]

    })

    st.dataframe(
        results,
        width='stretch'
    )

    # =============================================
    # COMPARACIÓN MODELOS
    # =============================================

    st.subheader(
        'Comparación de Modelos'
    )

    fig_models = px.bar(

        results,

        x='Modelo',

        y='RMSE',

        color='Modelo',

        text='RMSE',

        template='plotly_dark',

        color_discrete_sequence=[

            '#00F5FF',

            '#8B5CF6',

            '#F43F5E'

        ]

    )

    fig_models.update_layout(
        height=650
    )

    st.plotly_chart(
        fig_models,
        width='stretch'
    )

    # =============================================
    # FORECASTING
    # =============================================

    st.subheader(
        'Proyección a 7 Días'
    )

    forecast_df = pd.DataFrame({

        'Día': [

            1, 2, 3, 4, 5, 6, 7

        ],

        'Predicción': [

            12, 14, 11, 15, 16, 13, 17

        ]

    })

    fig_forecast = px.line(

        forecast_df,

        x='Día',

        y='Predicción',

        markers=True,

        template='plotly_dark'

    )

    fig_forecast.update_traces(

        line=dict(

            color='#00F5FF',

            width=5

        )

    )

    fig_forecast.update_layout(

        height=650,

        title='Forecasting Próximos 7 Días'

    )

    st.plotly_chart(
        fig_forecast,
        width='stretch'
    )

# =====================================================
# FOOTER
# =====================================================

st.markdown('---')

st.markdown(
    """
    <div style='
    text-align:center;
    color:#94A3B8;
    padding:20px;
    '>

    Airbnb Forecasting Dashboard

    <br>

    Odalys Pozo Orbe

    </div>
    """,
    unsafe_allow_html=True
)