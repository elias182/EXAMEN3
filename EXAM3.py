import streamlit as st
import pandas as pd
import base64
import streamlit.components.v1 as components
import generador_base as gen




@st.cache_data
def generar_vista_previa_placeholder():
    """Generar carnet de ejemplo cuando no hay datos completos."""
    return gen.generar_carnet(
        nombre="VISTA PREVIA",
        cargo="Carnet de Ejemplo",
        num_empleado="EMP-0000",
        color_fondo="#007bff",
        foto_perfil=None,
    )


def mostrar_vista_previa():
    """Mostrar carnet en tiempo real sincronizado con datos del usuario (Pregunta 7 y 8)."""
    nombre = st.session_state.nombre.strip()
    cargo = st.session_state.cargo.strip()
    num_empleado = st.session_state.num_empleado.strip()
    foto_perfil = st.session_state.get(f"foto_perfil_{st.session_state.uploader_key}", None)
    color_fondo = st.session_state.color_fondo

    if nombre and cargo and num_empleado and foto_perfil:
        carnet_bytes = gen.generar_carnet(
            nombre=nombre,
            cargo=cargo,
            num_empleado=num_empleado,
            color_fondo=color_fondo,
            foto_perfil=foto_perfil,
        )
    else:
        carnet_bytes = generar_vista_previa_placeholder()

    st.image(carnet_bytes, caption="Carnet generado en tiempo real", width=400)


def limpiar_datos():
    st.session_state.nombre = ""
    st.session_state.cargo = ""
    st.session_state.num_empleado = ""
    st.session_state.color_fondo = "#FFFFFF"
    # Cambiar la clave fuerza a Streamlit a reconstruir el file_uploader vacio.
    st.session_state.uploader_key += 1


def descargar_carnet():
    foto_perfil = st.session_state.get(f"foto_perfil_{st.session_state.uploader_key}", None)

    if not st.session_state.nombre.strip():
        st.warning("Debes ingresar el nombre.")
        return
    if not st.session_state.cargo.strip():
        st.warning("Debes ingresar el cargo.")
        return
    if not st.session_state.num_empleado.strip():
        st.warning("Debes ingresar el numero de empleado.")
        return
    if foto_perfil is None:
        st.warning("Debes subir una foto de perfil.")
        return

    carnet_png = gen.generar_carnet(
        nombre=st.session_state.nombre,
        cargo=st.session_state.cargo,
        num_empleado=st.session_state.num_empleado,
        color_fondo=st.session_state.color_fondo,
        foto_perfil=foto_perfil,
    )
    payload = base64.b64encode(carnet_png).decode("utf-8")
    components.html(
        f'''
        <a id="auto-download" href="data:image/png;base64,{payload}" download="{st.session_state.nombre}.png"></a>
        <script>
            document.getElementById("auto-download").click();
        </script>
        ''',
        height=0,
    )


if "uploader_key" not in st.session_state:
    st.session_state.uploader_key = 0

#DISEÑO DE LA PAGINA
#sidebar
st.set_page_config(page_title="Generador de Carnets", page_icon=":card_index:", layout="wide", initial_sidebar_state="expanded")

st.sidebar.title("Configuracion")
st.sidebar.text_input("Ingrese su nombre:", key="nombre")
st.sidebar.text_input("Ingrese su cargo:", key="cargo")
st.sidebar.text_input("Ingrese su num de empleado:", key="num_empleado")

st.sidebar.header("Estetica")
st.sidebar.color_picker("Color de fondo", key="color_fondo")

st.sidebar.header("Multimedia")
st.sidebar.file_uploader(
    "Sube tu foto de perfil",
    type=["jpg", "jpeg", "png"],
    key=f"foto_perfil_{st.session_state.uploader_key}",
)


# Estilos personalizados
st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 2.5em;
        font-weight: bold;
        color: #007bff;
        margin-bottom: 5px;
    }
    .main-subtitle {
        text-align: center;
        font-size: 1em;
        color: #666666;
        margin-bottom: 20px;
    }
    .section-header {
        text-align: center;
        font-size: 1.4em;
        font-weight: bold;
        color: #333333;
        margin-bottom: 10px;
    }
    .button-container {
        display: flex;
        gap: 10px;
        justify-content: center;
        margin-top: 15px;
    }
    .column-container {
        text-align: center;
        padding: 15px;
        background-color: #f8f9fa;
        border-radius: 10px;
        margin: 5px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">ID-GEN Pro</div>', unsafe_allow_html=True)
st.markdown('<div class="main-subtitle">Proyecto final: generador de identidad corporativa</div>', unsafe_allow_html=True)

col_vista, col_exportar = st.columns(2, gap="small")

with col_vista:
    
    st.markdown('<div class="section-header">Vista previa</div>', unsafe_allow_html=True)
    mostrar_vista_previa()
    st.markdown('</div>', unsafe_allow_html=True)

with col_exportar:
    
    st.markdown('<div class="section-header">Exportar</div>', unsafe_allow_html=True)
    st.markdown(
        '<p style="text-align: center; color: #666666; margin-bottom: 15px;">Verifica que los datos sean correctos, la imagen se descargará en formato PNG</p>',
        unsafe_allow_html=True
    )
    col_btn1, col_btn2 = st.columns(2, gap="small")
    with col_btn1:
        st.button("📥 Descargar", on_click=descargar_carnet, use_container_width=True)
    with col_btn2:
        st.button("🗑️ Limpiar", on_click=limpiar_datos, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
	


