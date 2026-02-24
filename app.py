import streamlit as st
import pandas as pd
import requests
from io import StringIO

# --- 1. CONFIGURACIÓN ---
st.set_page_config(
    page_title="TechFoods | Visor Operativo",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. CSS (ESTÉTICA CONSOLIDADA) ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; background-color: #F8FAFC; }

    .stButton > button {
        transition: all 0.25s ease-in-out !important;
        border: none !important;
        width: 400px !important;
        height: 70px !important;
        font-size: 1.2rem !important;
        margin: 12px auto !important;
        display: block !important;
        background-color: #003a80 !important;
        color: white !important;
        font-weight: 700 !important;
        border-radius: 6px !important;
    }
    .stButton > button:hover {
        background-color: #0056b3 !important;
        transform: scale(1.02) !important;
        box-shadow: 0 10px 20px rgba(0, 58, 128, 0.3) !important;
    }

    [data-testid="stSidebar"] { background-color: #00204a !important; }
    [data-testid="stSidebar"] * { color: white !important; }
    [data-testid="stSidebar"] div[data-baseweb="select"] * { color: #00204a !important; }
    
    .sidebar-area-title {
        border-left: 6px solid #0078d4;
        padding-left: 15px;
        margin: -40px 0 30px 0; 
    }
    .sidebar-area-title h2 { margin: 0; font-size: 1.7rem; font-weight: 800; }

    [data-testid="stSidebar"] .stButton > button {
        width: 100% !important;
        max-width: 100% !important;
        height: 50px !important;
        background-color: rgba(255,255,255,0.1) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        margin: 5px 0 !important;
        display: flex !important;
        justify-content: center !important;
        text-align: center !important;
    }

    div[data-testid="stMetric"] {
        margin-top: -30px !important;
        padding: 25px !important;
        background-color: white !important;
        border-left: 10px solid #00204a !important;
        border-radius: 8px !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. MOTOR DE DATOS ---
def to_numeric_clean(x):
    if pd.isna(x) or str(x).strip() == "": return 0.0
    try:
        val = str(x).replace(' ', '').replace('.', '').replace(',', '.')
        return float(val)
    except:
        return 0.0

@st.cache_data(ttl=600)
def load_data(gid):
    url = f"https://docs.google.com/spreadsheets/d/e/2PACX-1vRvvPMGtt90ecNi_1hzMO8xksbNG9hak5r30WQkljKPpvvsuhDE3UOrfyta9AvWynEZ2c5ZWyRlHqv8/pub?gid={gid}&single=true&output=csv"
    try:
        r = requests.get(url)
        r.encoding = 'utf-8' 
        df = pd.read_csv(StringIO(r.text), dtype=str, keep_default_na=False)
        df.columns = [str(c).strip().upper() for c in df.columns]
        
        if 'PEDIDO' in df.columns:
            df = df[df['PEDIDO'].astype(str).str.strip() != ""].copy()
        df = df.replace(["nan", "NaN", "None", "null", "NULL"], "")
        return df
    except:
        return pd.DataFrame()

# --- 4. NAVEGACIÓN ---
if 'view' not in st.session_state: st.session_state.view = 'home'

def set_view(v, gid=None, name=None):
    st.session_state.view = v
    if gid: st.session_state.area_gid = gid
    if name: st.session_state.area_name = name

# --- VISTAS ---
if st.session_state.view == 'home':
    # 1. Contenedor principal con alineación a la izquierda
    # Aumentamos el padding-top para bajar un poco todo el bloque si es necesario
    st.markdown('<div style="padding-top: 10vh; padding-left: 8%; text-align: left;">', unsafe_allow_html=True)
    
    # 2. El Logo
    try:
        # Colocamos el logo y usamos un margen inferior para separarlo del título
        st.image("logo.png", width=400)
        # Este pequeño espacio vacío actúa como un separador extra
        st.markdown('<div style="margin-bottom: 70px;"></div>', unsafe_allow_html=True)
    except:
        pass

    # 3. El Título y Subtítulo
    st.markdown("""
        <p style="font-size: 3.5rem; font-weight: 800; color: #00204a; margin: 0; line-height: 1.1;">
            SEGUIMIENTO DE PEDIDOS
        </p>
        <p style="font-size: 1.3rem; color: #64748B; margin-top: 20px; margin-bottom: 50px;">
            Bienvenido(a) al visor de pedidos realizados a producción.
        </p>
    """, unsafe_allow_html=True)
    
    # 4. El Botón
    # Mantenemos el botón alineado a la izquierda para seguir la estructura
    st.button("INGRESAR AL SISTEMA ➔", on_click=set_view, args=('selection',))
    
    st.markdown('</div>', unsafe_allow_html=True)

elif st.session_state.view == 'selection':
    st.markdown('<div style="display: flex; flex-direction: column; align-items: center; text-align: center; padding-top: 8vh;">', unsafe_allow_html=True)
    st.markdown('<p style="font-size: 3.5rem; font-weight: 800; color: #00204a; margin-bottom: 0;">SELECCIONE</p>', unsafe_allow_html=True)
    st.markdown('<p style="font-size: 1.3rem; color: #64748B; margin-bottom: 50px;">Elija una de las siguientes Opciones</p>', unsafe_allow_html=True)
    st.button("IMPRESIÓN", on_click=set_view, args=('dashboard', '1234877225', 'IMPRESIÓN'))
    st.button("CORTE Y CORRUGADO", on_click=set_view, args=('dashboard', '1402197128', 'CORTE Y CORRUGADO'))
    st.button("REFILADO", on_click=set_view, args=('dashboard', '1494894830', 'REFILADO'))
    st.markdown("<br>", unsafe_allow_html=True)
    st.button("⬅ VOLVER AL INICIO", on_click=set_view, args=('home',))
    st.markdown('</div>', unsafe_allow_html=True)

elif st.session_state.view == 'dashboard':
    df_raw = load_data(st.session_state.area_gid)
    
    with st.sidebar:
        # Título del Área
        st.markdown(f'<div class="sidebar-area-title"><h2>{st.session_state.area_name}</h2></div>', unsafe_allow_html=True)
        
        # Filtros de búsqueda
        if not df_raw.empty:
            f_est = st.radio("📊 ESTATUS", ["Todos", "Pendientes", "Completados"])
            f_ped = st.multiselect("🔢 N° PEDIDO", sorted(df_raw['PEDIDO'].unique()), placeholder="")
            f_cli = st.multiselect("👤 CLIENTE", sorted(df_raw['CLIENTE'].unique()), placeholder="")
            
            p_col, c_col = 'PRODUCTO', 'CODIGO PT'
            mix_opts = sorted(list(set((df_raw[p_col].unique().tolist() if p_col in df_raw else []) + (df_raw[c_col].unique().tolist() if c_col in df_raw else []))))
            f_mix = st.multiselect("📦 PRODUCTO / CÓDIGO", [x for x in mix_opts if x], placeholder="")
        
        # Espaciado y Botones de acción
        st.markdown("<div style='height: 10vh;'></div>", unsafe_allow_html=True)
        if st.button("🔄 ACTUALIZAR DATOS"):
            st.cache_data.clear()
            st.rerun()
        if st.button("📋 CAMBIAR SELECCIÓN"):
            set_view('selection')
            st.rerun()

        st.markdown("<div style='height: 5vh;'></div>", unsafe_allow_html=True)
        st.markdown("""
            <div style="text-align: center; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 20px;">
                <p style="color: rgba(255,255,255,0.4) !important; font-size: 0.75rem !important; font-family: 'Inter', sans-serif;">
                    ©TechFoods 2026 <br>
                    Elaborado por <b>Luciano Ríos</b>
                </p>
            </div>
        """, unsafe_allow_html=True)

    
    if not df_raw.empty:
        df_v = df_raw.copy()
        d_col = next((c for c in df_v.columns if "DIAS" in c), "DIAS PARA ENTREGA")
        status_col = next((c for c in df_v.columns if any(x in c for x in ["COMPLETO", "LISTO"])), "COMPLETO")
        
        # 1. Lógica de datos (Booleana)
        df_v[status_col] = df_v[status_col].astype(str).str.upper().isin(['TRUE', 'SI', '1', 'VERDADERO'])
        df_v[d_col] = df_v[d_col].apply(to_numeric_clean)

        # 2. Aplicar Filtros
        if f_ped: df_v = df_v[df_v['PEDIDO'].isin(f_ped)]
        if f_cli: df_v = df_v[df_v['CLIENTE'].isin(f_cli)]
        if f_mix:
            mask = df_v['PRODUCTO'].isin(f_mix) if 'PRODUCTO' in df_v.columns else False
            if 'CODIGO PT' in df_v.columns: mask |= df_v['CODIGO PT'].isin(f_mix)
            df_v = df_v[mask]
        
        if f_est == "Pendientes": df_v = df_v[df_v[status_col] == False]
        elif f_est == "Completados": df_v = df_v[df_v[status_col] == True]

        # 3. Preparar visualización (Emojis)
        df_display = df_v.copy()
        df_display[status_col] = df_display[status_col].map({True: "✅", False: "⏳"})

        # --- 4. Renderizado de KPIs (UNA SOLA VEZ) ---
        k1_val = len(df_v)
        k2_val = len(df_v[df_v[status_col] == False])
        crit_count = len(df_v[(df_v[d_col] <= 3) & (df_v[status_col] == False)])
        f_sum = df_v['FALTANTE'].apply(to_numeric_clean).sum() if 'FALTANTE' in df_v.columns else 0

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("📦 PEDIDOS", k1_val)
        k2.metric("⏳ PENDIENTES", k2_val)
        k3.metric("🚨 <= 3 DIAS / ATRASADOS", crit_count)
        k4.metric("📉 FALTANTE (MT/UN)", f"{int(f_sum):,}".replace(",", "."))

        # --- 5. TABLA OPTIMIZADA (UNA SOLA VEZ) ---
        orden_final = ['PEDIDO', status_col, 'OP ASIGNADA', 'CLIENTE', 'MATERIA PRIMA', 'PRODUCTO', 'CODIGO PT', 'CANTIDAD SOLICITADA EN MT', 'CANTIDAD PRODUCIDA', 'FALTANTE', d_col]
        excluir = ['CANTIDAD PEDIDA (MT)', 'FACTOR', 'OC', 'IMPRESO', 'CANTIDAD SALIDA', 'NOTA']
        
        columnas_finales = [c for c in orden_final if c in df_display.columns]
        extras = [c for c in df_display.columns if c not in columnas_finales and c not in excluir]
        
        st.dataframe(
            df_display[columnas_finales + extras], 
            use_container_width=True,
            height=680,
            hide_index=True,
            column_config={
                status_col: st.column_config.TextColumn("ESTADO", help="✅ Completado | ⏳ Pendiente"),
                d_col: st.column_config.NumberColumn("📅 DIAS PARA ENTREGA", format="%d"),
                "OP ASIGNADA": st.column_config.TextColumn("👷 OP ASIGNADA"),
            }
        )