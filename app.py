import streamlit as st
import pipedrive_api as api
import re
import html
import base64
import os

# Page config
st.set_page_config(page_title="Projercial Intelligence", layout="wide", page_icon="logo-branco.png")

# Read logo as base64 for HTML embedding
logo_b64 = ""
if os.path.exists("logo-branco.png"):
    with open("logo-branco.png", "rb") as f:
        logo_b64 = base64.b64encode(f.read()).decode()

# Global CSS for branding
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700&display=swap');

    html, body, [class*="css"] {
font-family: 'Space Grotesk', sans-serif !important;
}


    /* Clean Apple-ish header */
    .clean-header {
        display: flex;
        align-items: center;
        margin-bottom: 20px;
    }
    .clean-header img {
        height: 64px; 
        margin-right: 20px;
    }
    .clean-header h1 {
        color: #e2e8f0 !important; /* using the base text color */
        font-weight: 300 !important; /* clean light font weight like the screenshot */
        font-size: 3.2rem !important;
        margin: 0 !important;
        padding: 0 !important;
        line-height: 1 !important;
        border: none !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Session State
if 'selected_deal' not in st.session_state:
    st.session_state.selected_deal = None

# Custom field keys mapped to names
FIELD_LINK_DRIVE = 'ede9bf995bb2d7e50ea8ffbfd24cb56e72232ff0'
FIELD_SETOR = '6ea1ea74da5fbb8cb6a8dd741a96a9bc8b4e379f'
FIELD_POSITION = '54dfa4cb1118103bebc367d6e0ae574df374d478'

# Sector Enums Mapping
MAPPING_SETOR = {
    '244': 'Não possui setor - Pessoa Física', '156': 'Computer Software & Internet',
    '157': 'Consumer Goods & Services', '158': 'Education', '159': 'Energy & Environment',
    '160': 'Entertainment', '161': 'Financial Services', '162': 'Food & Beverages',
    '163': 'Health & Fitness', '164': 'Human Resources', '165': 'Industrial',
    '166': 'Insurance', '167': 'Information Technology & Services', '168': 'Logistics & Supply Chain',
    '169': 'Marketing', '170': 'Outsourcing', '171': 'Real Estate', '172': 'Retail',
    '173': 'Telecommunications', '174': 'Agronegócio', '176': 'Veterinary',
    '177': 'Chemicals', '178': 'Architecture and Planning', '179': 'Airlines and Aviation',
    '180': 'Hospitality', '181': 'Construction', '182': 'Security', '196': 'Pharmaceutical Manufacturing',
    '198': 'Engineering Services', '199': 'Advertising Services', '313': 'Business Consulting and Services'
}

def load_data():
    if 'users' not in st.session_state:
        st.session_state.users = {u['id']: u['name'] for u in api.get_users()}
    if 'organizations' not in st.session_state:
        st.session_state.organizations = {o['id']: o['name'] for o in api.get_organizations()}

def parse_html_to_markdown(raw_html):
    """Converts Pipedrive HTML notes into clean markdown."""
    if not raw_html:
        return ""
    text = raw_html.replace('\\n', ' ')
    # Convert strong/bold
    text = re.sub(r'<(b|strong)[^>]*>', '**', text)
    text = re.sub(r'</(b|strong)>', '**', text)
    # Convert breaks and paragraphs
    text = re.sub(r'<br\\s*/?>', '\\n', text)
    text = re.sub(r'</p>', '\\n\\n', text)
    text = re.sub(r'</div>', '\\n', text)
    # Strip remaining tags
    text = re.sub(r'<[^>]+>', '', text)
    return html.unescape(text).strip()

def render_global_header():
    """Renders the custom clean header with the logo and light title."""
    img_tag = f'<img src="data:image/png;base64,{logo_b64}" />' if logo_b64 else ''
    header_html = f"""
    <div class="clean-header">
        {img_tag}
        <h1>Projercial Intelligence</h1>
    </div>
    <p style="color: #94a3b8; font-size: 0.95rem; margin-top: -20px; margin-bottom: 40px;">
        Analise reuniões e mapeie oportunidades em um clique.
    </p>
    """
    st.markdown(header_html, unsafe_allow_html=True)

def render_page_1():
    render_global_header()
    
    with st.spinner("Carregando Dados Iniciais..."):
        load_data()
        
    users = st.session_state.users

    # Custom CSS for the Search UI
    st.markdown("""
        <style>
            /* Make the search mode selectbox distinctly smaller and transparent */
            .stSelectbox:first-of-type > div[data-baseweb="select"] {
                width: 250px !important;
                background-color: transparent !important;
                border-color: #3f3f46ff !important;
            }
            .stSelectbox:first-of-type label {
                color: #94a3b8 !important;
            }
            
            /* Match search bar and filter backgrounds to app base bg */
            .stTextInput > div > div > input,
            div[data-baseweb="select"] {
                background-color: #080814ff !important;
            }
        </style>
    """, unsafe_allow_html=True)
    
    search_mode = st.selectbox(
        "🔎 Pesquisar por", 
        options=["Título do card", "Empresa"],
        label_visibility="visible"
    )
    
    st.write("") # small vertical padding

    # Full width layout: give the search bar and filter all available space
    col_search, col_filter = st.columns([8, 2])
    
    with col_search:
        # Native Streamlit dynamic text search
        search_query = st.text_input(
            "Digite o termo de busca",
            label_visibility="collapsed",
            placeholder=f"🔍 Digite o {'título do card' if search_mode == 'Título do card' else 'nome da empresa'}..."
        )

    with col_filter:
        # index=None makes it blank by default. Users can click and search/type.
        user_options = list(users.values())
        user_filter = st.selectbox(
            "Owner", 
            options=user_options, 
            index=None,
            placeholder="👤 Owner (Filtro)",
            label_visibility="collapsed"
        )

    # Stream the search dynamically
    if search_query and len(search_query) >= 2:
        with st.spinner("Pesquisando Deals..."):
            found_deals = api.search_deals(search_query)
            
            # Apply Owner Filter dynamically after search if an owner is selected
            if user_filter and user_filter != "":
                user_id = [k for k, v in users.items() if v == user_filter][0]
                found_deals = [d for d in found_deals if d.get('user_id', {}).get('id') == user_id]

            # Filter by search mode (if "Empresa", filter down the results to ensure match)
            if search_mode == "Empresa":
                found_deals = [d for d in found_deals if d.get('org_id') and search_query.lower() in d['org_id'].get('name', '').lower()]

        if not found_deals:
            st.info("Nenhum cards encontrado para a pesquisa informada.")
        else:
            st.write("---")
            st.subheader(f"Resultados Encontrados: {len(found_deals)}")
            
            # Render results as a Table
            with st.container(border=True):
                # Table Header
                col_t, col_e, col_o, col_a = st.columns([4, 3, 3, 2])
                col_t.markdown("**Título**")
                col_e.markdown("**Empresa**")
                col_o.markdown("**Owner**")
                col_a.markdown("**Ação**")
                
                st.divider()
                
                # Table Rows
                for d in found_deals:
                    org_name = d.get('org_id', {}).get('name', 'N/A') if d.get('org_id') else 'N/A'
                    
                    # Fix Owner Name rendering. 
                    # itemSearch returns 'owner' id logic, and search_deals maps it to user_id.
                    # It is usually a string representing the ID, or a dict. Let's try matching with session state instead.
                    user_id_obj = d.get('user_id')
                    owner_id = user_id_obj.get('id') if isinstance(user_id_obj, dict) else user_id_obj
                    owner_name = users.get(owner_id, 'N/A') if owner_id else 'N/A'
                    
                    r_t, r_e, r_o, r_a = st.columns([4, 3, 3, 2], vertical_alignment="center")
                    r_t.write(d.get('title', 'Sem título'))
                    r_e.write(org_name)
                    r_o.write(owner_name)
                    with r_a:
                        if st.button("Abrir ↗", key=f"btn_open_{d['id']}", use_container_width=True):
                            with st.spinner("Buscando detalhes do card..."):
                                full_deal = api.get_deal(d["id"])
                                st.session_state.selected_deal = full_deal
                                st.rerun()
                    st.markdown("<hr style='margin: 0px;'>", unsafe_allow_html=True)

def handle_enrich_ata(payload):
    st.success("JSON para enriquecer:")
    st.json(payload)

def render_page_2():
    render_global_header()
        
    deal = st.session_state.selected_deal
    
    if st.button("⬅ Voltar"):
        st.session_state.selected_deal = None
        st.rerun()
        
    with st.spinner("Carregando detalhes do card..."):
        # Handles Pipedrive relationship fields which could map to 'value' or 'id'
        person_id_data = deal.get('person_id')
        person_id = person_id_data.get('value', person_id_data.get('id')) if isinstance(person_id_data, dict) else person_id_data
        
        org_id_data = deal.get('org_id')
        org_id = org_id_data.get('value', org_id_data.get('id')) if isinstance(org_id_data, dict) else org_id_data
        
        person_data = api.get_person(person_id) if person_id else {}
        org_data = api.get_organization(org_id) if org_id else {}
        notes_data = api.get_deal_notes(deal.get('id'))
        
    # Also fetch names directly from deal if present, as fallback
    deal_org_name = deal.get('org_name') or (org_id_data.get('name') if isinstance(org_id_data, dict) else 'N/A')
    deal_person_name = deal.get('person_name') or (person_id_data.get('name') if isinstance(person_id_data, dict) else 'N/A')
    
    org_name = org_data.get('name') or deal_org_name
    org_setor_id = str(deal.get(FIELD_SETOR, ''))
    # Clean up empty strings or None values appropriately
    org_setor = MAPPING_SETOR.get(org_setor_id, f"Desconhecido (ID: {org_setor_id})" if org_setor_id and org_setor_id != 'None' else "N/A")

    user_id_data = deal.get('user_id') or deal.get('creator_user_id', {})
    owner_name = user_id_data.get('name') if isinstance(user_id_data, dict) else deal.get('owner_name', 'N/A')
    
    person_name = person_data.get('name') or deal_person_name
    person_position = person_data.get(FIELD_POSITION, "N/A")
    linkedin = org_data.get('linkedin', 'N/A')
    website = org_data.get('website', 'N/A')
    drive_link = deal.get(FIELD_LINK_DRIVE, "N/A")
    
    col_header1, col_header2 = st.columns([3, 1])
    with col_header1:
        st.header(f"Empresa: {org_name}")
        st.subheader(f"Pessoa: {person_name} ({person_position})")
        st.write(f"Website: {website} | LinkedIn: {linkedin}")
        st.write(f"Setor: {org_setor}")
    with col_header2:
        st.markdown("""
        <style>
            div[data-testid="stAlert"]:has(> div[data-testid="stMarkdownContainer"] p:contains("Owner:")) {
                background-color: #2a213bff !important;
                border-left-color: #8b5cf6ff !important;
                color: #f5f5f5ff !important;
            }
        </style>
        """, unsafe_allow_html=True)
        st.info(f"Owner: {owner_name}")
        
    st.divider()
    
    st.subheader("Notas")
    with st.container(border=True):
        if notes_data:
            for note in notes_data:
                clean_text = parse_html_to_markdown(note.get('content', ''))
                st.caption(f"Adicionado em: {note.get('add_time')}")
                # Use standard st.code to keep the markdown string raw with a natural top-right copy button
                st.code(clean_text, language="markdown")
                st.divider()
        else:
            st.write("Sem notas encontradas.")
            
    st.subheader("Link do Drive")
    with st.container(border=True):
        if drive_link and drive_link != "N/A":
            st.markdown(f"[Acessar Drive]({drive_link})")
            st.code(drive_link, language="text") # Easy copy button for the link
        else:
            st.write("Link não disponível.")
            
    st.subheader("Briefing e Detalhes")
    briefing_text = st.text_area("Insira o briefing e nuances do vendedor")
    uploaded_file = st.file_uploader("Anexar arquivo (áudio/vídeo)")
    
    st.divider()
    
    if st.button("Enriquecer Ata", use_container_width=True, type="primary"):
        # Process the file before payload assembly
        extracted_text = ""
        if uploaded_file:
            from pipeline import process_upload
            with st.spinner(f"Processando arquivo: {uploaded_file.name} (Isso pode demorar alguns minutos)..."):
                try:
                    extracted_text = process_upload(uploaded_file)
                    st.success(f"Arquivo '{uploaded_file.name}' processado com sucesso!")
                except Exception as e:
                    st.error(f"Erro ao processar arquivo: {e}")
            
        payload = {
            "org_name": org_name,
            "org_setor": org_setor,
            "person_name": person_name,
            "owner_name": owner_name,
            "person_position": person_position,
            "drive_link": drive_link,
            "briefing": briefing_text,
            "notes": notes_data,
            "uploaded_file_name": uploaded_file.name if uploaded_file else None,
            "extracted_text": extracted_text
        }
        handle_enrich_ata(payload)

if st.session_state.selected_deal is None:
    render_page_1()
else:
    render_page_2()

