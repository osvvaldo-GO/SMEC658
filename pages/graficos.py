from tkinter import Variable

import streamlit as st
import pandas as pd
import plotly.express as px
import utils as ut
# Configuración de la página
st.set_page_config("Gráficos",
    page_icon="📊"
    "wide",
    initial_sidebar_state="expanded"
)

ut.generarMenu()
df_inicial = ut.cargar_datos()
#prueba
#st.write(df_inicial)

tipos_de_graficos = [
    "Dispersión",
    "Histograma",
    "Cajas y Bigotes",
    "Violín",
    "Mapa de Calor",
    "Barras"
]

columnas_numericas = df_inicial.select_dtypes(include="number").columns.tolist()
columnas_categoricas = ["Enfermedad"]
alto=300
sel_color=px.colors.qualitative.Pastel1
#Dibujar lo que va en la barra lateral
with st.sidebar:
    st.divider()
    st.subheader("Configuración")

    #Caja de selección
    tipo_seleccionado = st.selectbox(label="Tipo de Gráfico", options=tipos_de_graficos)

#Dibujamos dentro del espacio principal
st.header("Gráficos de SMEC")
st.caption("Explora los diferentes gráficos de la data.")

with st.container(
    border=True,
    vertical_alignment="distribute",
    horizontal_alignment="center"
    ):

    if tipo_seleccionado == "Dispersión":
        #Este gáfico lo haremos de la siguiente manera:
        col_1, col_2, col_3 = st.columns(3)

        with col_1:
            x = st.selectbox("variable X", columnas_numericas, key="x")
        with col_2:
            #opciones_y = [opcion for opcion in columnas_numericas if opcion != x]
            #y = st.selectbox("Variable Y", opciones_y, key="y")
            y = st.selectbox("Variable Y", columnas_numericas, key="y")

        st.divider()
        #Títulos dinámicos
        st.markdown(f"<h4>{tipo_seleccionado} entre {x} vs {y}</h4>", unsafe_allow_html=True)
        
        #Hagamos el gráfico
        fig = px.scatter(
            data_frame=df_inicial,
            x=x,
            y=y,
            color=columnas_categoricas[0],
            color_discrete_sequence=sel_color,
            hover_data=df_inicial.columns,
            template="plotly"
        )

        fig.update_layout(height=alto)
        st.plotly_chart(
            figure_or_data=fig,
            width="content"
        )

    #SECCIÓN  DE BARRAS
    if tipo_seleccionado == "Barras":
            #Mantenemos columnas para los selectores
            col_1, col_2,col_3 = st.columns(3)

            with col_1:
                #para barras, el eje x suele funcionar mejor con var
                x = st.selectbox("Variable X (Categoría)", columnas_categoricas, key="x_barras")
            with col_2:
                #El eje Y define la altura por lo que se usan columnas numéricas
                y = st.selectbox("Variable Y (Métrica) ", columnas_numericas, key="y_barras")

            st.divider()
            st.markdown(
                f"<h4>Gráfico de {tipo_seleccionado} de {y} por {x}</h4>",
                unsafe_allow_html=True
            )

            #Cambiamos px.scatter por px.bar
            fig = px.bar(
                data_frame=df_inicial,
                x=y,
                y=x,
                
                color=x, #colorea las barras según la misma categoría del eje x
                color_discrete_sequence=sel_color,
                hover_data=df_inicial.columns,
                template="plotly"   
            )
            fig.update_layout(height=alto)
            st.plotly_chart(
                figure_or_data=fig,
                use_container_width=True #Nota: Se cambió width=content por este parámetro
            )         
            
    #Gráfico de histograma
    if tipo_seleccionado == "Histograma":
        col_1, col_2, col_3 = st.columns(3)

        with col_1:
            x = st.selectbox("Variable X", columnas_numericas, key="x_hist")
        
        st.divider()
        st.markdown(f"<h4>{tipo_seleccionado} de {x}</h4>", unsafe_allow_html=True)
        
        fig = px.histogram(
            data_frame=df_inicial,
            x=x,
            color=columnas_categoricas[0],
            color_discrete_sequence=sel_color,
            hover_data=df_inicial.columns,
            template="plotly"
        )

        fig.update_layout(height=alto)
        st.plotly_chart(
            figure_or_data=fig,
            width="content"
        )
    
    #Gráfico de histograma
    if tipo_seleccionado == "Histograma":
        col_1, col_2, col_3 = st.columns(3)

        with col_1:
            variable = st.selectbox(label="Variable",
                            options=columnas_numericas)
        
        st.divider()
        st.markdown(f"{tipo_seleccionado} -> {variable}", text_alignment="center")       
        
        fig = px.histogram(data_frame=df_inicial,
            x=variable,
            color=columnas_categoricas[0],
            color_discrete_sequence=sel_color,
            barmode="overlay",
            marginal="box",
            template="plotly"
           
        )

        fig.update_layout(height=alto,
                          bargap=0.2,
                          bargroupgap=0.2,
                          yaxis_title_text="Pacientes",
                          )
        
        st.plotly_chart(
            figure_or_data=fig,
            width="content"
        )
    #Cajas y bigotes
    if tipo_seleccionado == "Cajas y Bigotes":
        col_1, col_2, col_3 = st.columns(3)

        with col_1:
            variable = st.selectbox(label="Variable",
                            options=columnas_numericas)
        
        st.divider()
        st.markdown(f"{tipo_seleccionado} -> {variable}", text_alignment="center")       
        
        fig = px.box(data_frame=df_inicial,
            x=variable,
            y=columnas_categoricas[0],
            color=columnas_categoricas[0],
            color_discrete_sequence=sel_color,
            points="all", # ['all', 'outliers', 'suspectedoutliers', False]
            template="plotly"
           
        )

        fig.update_layout(height=alto,
                          yaxis_title_text="Diagnóstico")
        
        st.plotly_chart(
            figure_or_data=fig,
            width="content"
        )

    



