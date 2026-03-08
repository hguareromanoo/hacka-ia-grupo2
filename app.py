import streamlit as st
import pipedrive_api as api
import re
import html
import base64
import os

# Page config
st.set_page_config(page_title="Projercial Intelligence", layout="wide", page_icon="logo-branco.png")

# Read logos as base64 for HTML embedding
logo_b64 = ""
if os.path.exists("logo-branco.png"):
    with open("logo-branco.png", "rb") as f:
        logo_b64 = base64.b64encode(f.read()).decode()

logo_capacete_b64 = ""
if os.path.exists("capacete-pj.png"):
    with open("capacete-pj.png", "rb") as f:
        logo_capacete_b64 = base64.b64encode(f.read()).decode()

# Global CSS for branding
st.markdown("""
<style>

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
    
    /* Loading Animation */
    @keyframes spin {
        100% { transform: rotate(360deg); }
    }
    .loading-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        height: 60vh;
        text-align: center;
    }
    .spinning-logo {
        height: 100px;
        animation: spin 3s linear infinite;
        margin-bottom: 20px;
    }
    
    /* Custom Styling for Grid Results - Apple Sleek Dark Mode */
    .metric-card-black {
        background-color: transparent;
        border: 1px solid #27272a;
        padding: 24px;
        border-radius: 16px;
        height: 100%;
        color: #e2e8f0;
    }
    .metric-card-blue {
        background-color: transparent;
        border: 1px solid #1e3a8a;
        padding: 24px;
        border-radius: 16px;
        height: 100%;
        color: #e2e8f0;
    }
    .metric-card-purple {
        background-color: transparent;
        border: 1px solid #581c87;
        padding: 24px;
        border-radius: 16px;
        color: #e2e8f0;
    }
    .metric-card-yellow {
        background-color: transparent;
        border: 1px solid #854d0e;
        padding: 24px;
        border-radius: 16px;
        height: 100%;
        color: #e2e8f0;
    }
    .unmapped-item-card {
        background-color: #0d0d14;
        border: 1px solid #27272a;
        padding: 16px;
        margin-bottom: 12px;
        border-radius: 12px;
        color: #e2e8f0;
        transition: transform 0.2s ease, background-color 0.2s ease;
    }
    .unmapped-item-card:hover {
        background-color: #1a1a24;
        transform: translateY(-1px);
    }
    
    /* Clean Expanders matching Apple feel */
    .streamlit-expanderHeader {
        background-color: transparent !important;
        border-bottom: 1px solid #27272a !important;
        font-weight: 500 !important;
        color: #e2e8f0 !important;
        font-size: 1.15rem !important;
        padding-top: 1.5rem !important;
        padding-bottom: 1.5rem !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Session State
if 'selected_deal' not in st.session_state:
    st.session_state.selected_deal = None
if 'is_processing' not in st.session_state:
    st.session_state.is_processing = False
if 'processing_status' not in st.session_state:
    st.session_state.processing_status = "Iniciando processamento..."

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
    text = raw_html.replace('\n', ' ')
    # Convert strong/bold
    text = re.sub(r'<(b|strong)[^>]*>', '**', text)
    text = re.sub(r'</(b|strong)>', '**', text)
    # Convert breaks and paragraphs
    text = re.sub(r'<br\s*/?>', '\n', text)
    text = re.sub(r'</p>', '\n\n', text)
    text = re.sub(r'</div>', '\n', text)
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

def render_loading_box():
    """Renders the inline loading box with the rotating helmet."""
    img_tag = f'<img src="data:image/png;base64,{logo_capacete_b64}" class="spinning-logo" />' if logo_capacete_b64 else '⏳'
    
    st.markdown(f"""
        <div class="loading-container" style="height: auto; padding-top: 20px; padding-bottom: 20px;">
            {img_tag}
            <h3 style="color: #e2e8f0; font-weight: 300; margin-top: 10px;">Processando...</h3>
        </div>
    """, unsafe_allow_html=True)
    
    # Return placeholder for the subtitle status
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        return st.empty()

def render_dynamic_sources():
    st.subheader("Informações Adicionais")
    st.caption("adicione informações relevantes, como a ficha de demanda, um briefing sobre o escopo ou sobre o card, áudios, links ou drives relevantes.")
    if "sources" not in st.session_state:
        st.session_state.sources = []
        
    for i, source in enumerate(st.session_state.sources):
        with st.container(border=True):
            col1, col2 = st.columns([9, 1])
            with col1:
                source_type = st.selectbox(
                    "Tipo de Fonte", 
                    options=["Link Drive", "Link Website", "Texto", "Arquivo (Áudio/PDF/Vídeo)"],
                    key=f"source_type_{i}",
                    index=["Link Drive", "Link Website", "Texto", "Arquivo (Áudio/PDF/Vídeo)"].index(source.get("type", "Arquivo (Áudio/PDF/Vídeo)")) if source.get("type", "Arquivo (Áudio/PDF/Vídeo)") in ["Link Drive", "Link Website", "Texto", "Arquivo (Áudio/PDF/Vídeo)"] else 3
                )
                st.session_state.sources[i]["type"] = source_type
                
                if source_type == "Arquivo (Áudio/PDF/Vídeo)":
                    file = st.file_uploader("Anexar arquivo", key=f"source_file_{i}", accept_multiple_files=False)
                    st.session_state.sources[i]["file"] = file
                elif source_type == "Link Drive" or source_type == "Link Website":
                    link = st.text_input("Cole o link aqui", key=f"source_link_{i}", value=source.get("link", ""))
                    st.session_state.sources[i]["link"] = link
                else:
                    text = st.text_area("Cole a transcrição ou texto", key=f"source_text_{i}", value=source.get("text", ""))
                    st.session_state.sources[i]["text"] = text
            with col2:
                st.write("")
                st.write("")
                if st.button("🗑️", key=f"remove_source_{i}"):
                    st.session_state.sources.pop(i)
                    st.rerun()

    if st.button("➕ Adicionar Fonte", use_container_width=True):
        st.session_state.sources.append({"type": "Arquivo (Áudio/PDF/Vídeo)"})
        st.rerun()

def process_dynamic_sources():
    from pipeline import process_upload
    if 'processed_files' not in st.session_state:
        st.session_state.processed_files = {}

    extracted_texts = []
    drive_link = None
    uploaded_files_names = []
    needs_processing = False
    files_to_process = []
    
    for s in st.session_state.sources:
        if s["type"] == "Arquivo (Áudio/PDF/Vídeo)" and s.get("file"):
            files_to_process.append(s["file"])
            uploaded_files_names.append(s["file"].name)
            if s["file"].name not in st.session_state.processed_files:
                needs_processing = True
        elif s["type"] in ["Link Drive", "Link Website"] and s.get("link"):
            extracted_texts.append(f"[Link Adicional {s['type']}]: {s.get('link')}")
        elif s["type"] == "Texto" and s.get("text"):
            extracted_texts.append(s.get("text"))
            
    if files_to_process:
        if needs_processing:
            with st.spinner("Processando arquivos locais (Isso pode demorar)..."):
                extracted_file_text = process_upload(files_to_process, st.session_state.processed_files)
                extracted_texts.append(extracted_file_text)
        else:
            extracted_file_text = process_upload(files_to_process, st.session_state.processed_files)
            extracted_texts.append(extracted_file_text)
            
    return "\\n\\n".join(extracted_texts), uploaded_files_names

def render_page_1():
    render_global_header()
    
    with st.spinner("Carregando Dados..."):
        load_data()
        
    users = st.session_state.users
    user_options = list(users.values())

    input_mode = st.radio("Modo de Inserção", ["Buscador Pipedrive", "Inserção Manual"], horizontal=True, key="input_mode")
    st.write("")

    if input_mode == "Inserção Manual":
        st.subheader("Dados do Negócio")
        col1, col2 = st.columns(2)
        with col1:
            org_name = st.text_input("Empresa")
            person_name = st.text_input("Nome do Contato")
            owner_name = st.selectbox("Owner", options=user_options, index=None, placeholder="Selecione o Owner")
        with col2:
            org_setor_name = st.selectbox("Setor", options=list(MAPPING_SETOR.values()), index=None, placeholder="Selecione o Setor")
            person_position = st.text_input("Cargo do Contato")
            
        st.divider()
        st.subheader("Ata da Reunião (Requisitos e Anotações)")
        manual_ata = st.text_area("Descreva os tópicos discutidos ou cole a ata aqui.", height=150)
        
        st.divider()
        st.subheader("Transcrição")
        transcricao_type = st.radio("Como deseja enviar a transcrição oficial?", ["Colar Texto", "Link do Drive"], horizontal=True)
        manual_drive_link = "N/A"
        manual_transcricao = ""
        
        if transcricao_type == "Colar Texto":
            manual_transcricao = st.text_area("Cole a transcrição da gravação aqui", height=200)
        else:
            manual_drive_link = st.text_input("Cole o Link do Drive contendo o Áudio/Vídeo", placeholder="https://drive.google.com/...")
            
        st.divider()
        render_dynamic_sources()
        st.divider()
        
        if st.button("Enriquecer Ata", use_container_width=True, type="primary"):
            extracted_text, up_files = process_dynamic_sources()
            
            # Combine the explicit text pieces into final payload blocks
            # - additional_info (extracted_text) goes into briefing parameter for the AI to consider it 'Adicional'
            # - transcricao explicitly goes to extracted_text
            # - ata goes into 'notes' (mocks Pipedrive Deal Notes structure)
            notes_mock = []
            if manual_ata:
                notes_mock.append({"content": manual_ata, "add_time": "Agora (Manual)"})
                
            payload = {
                "org_name": org_name or "N/A",
                "org_setor": org_setor_name or "N/A",
                "person_name": person_name or "N/A",
                "owner_name": owner_name or "N/A",
                "person_position": person_position or "N/A",
                "drive_link": manual_drive_link if manual_drive_link else "N/A",
                "briefing": extracted_text,
                "notes": notes_mock,
                "uploaded_file_name": up_files,
                "extracted_text": manual_transcricao,
                "is_manual_transcription": True if (not manual_drive_link or manual_drive_link == "N/A") else False
            }
            handle_enrich_ata(payload)
        return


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
    import asyncio
    from graph_skeleton import build_graph
    
    # Mount the visual loading box immediately under the button
    status_placeholder = render_loading_box()
    status_placeholder.markdown("<p style='text-align: center; color: #94a3b8; font-size: 1.1rem;'>Iniciando processamento...</p>", unsafe_allow_html=True)
    
    app_graph = build_graph()
    
    node_messages = {
        "get_context": "Coletando contexto histórico da organização...",
        "process_media_at_drive": "Extraíndo e transcrevendo mídias de contexto...",
        "enrich_notes": "Analisando contexto e gerando ata enriquecida...",
        "mapeamento": "Mapeando requisitos do escopo...",
        "get_similar_propostas": "Buscando propostas em casos análogos do histórico...",
        "format_response": "Formatando resultados finais..."
    }
    
    # Wrap astream iteration purely internally without state rerun hijacks
    async def _stream_execution():
        final_state = None
        try:
            async for event in app_graph.astream(payload):
                for node_name, state_update in event.items():
                    if node_name in node_messages:
                        val = node_messages[node_name]
                        status_placeholder.markdown(f"<p style='text-align: center; color: #94a3b8; font-size: 1.1rem;'>{val}</p>", unsafe_allow_html=True)
                    if node_name == "format_response":
                        final_state = state_update
            
            if final_state:
                st.session_state.enrich_result = final_state.get("final_response", {})
            else:
                # Fallback if streaming breaks
                final_state = await app_graph.ainvoke(payload)
                st.session_state.enrich_result = final_state.get("final_response", {})
        except Exception as e:
            st.error(f"Erro ao executar pipeline: {e}")
            
    # Run loop synchronously inline
    asyncio.run(_stream_execution())
    
    # Once loop completes successfully, we rerun to trigger render_page_3 automatically
    if st.session_state.get("enrich_result"):
        st.rerun()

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
            
    render_dynamic_sources()
    
    st.divider()

    if st.button("Enriquecer Ata", use_container_width=True, type="primary"):
        extracted_text, up_files = process_dynamic_sources()
        final_drive_link = drive_link if drive_link and drive_link != "N/A" else "N/A"

        payload = {
            "org_name": org_name,
            "org_setor": org_setor,
            "person_name": person_name,
            "owner_name": owner_name,
            "person_position": person_position,
            "drive_link": final_drive_link,
            "briefing": extracted_text,  # Additional info maps to briefing
            "notes": notes_data,
            "uploaded_file_name": up_files,
            "extracted_text": "", # explicit transcription is manual only. For Pipedrive, the system pulls drive_link transcriptions inside the node.
            "is_manual_transcription": True if final_drive_link == "N/A" else False
        }
        handle_enrich_ata(payload)

def render_page_3():
    render_global_header()
    
    result = st.session_state.get("enrich_result", {})
    deal = st.session_state.get("selected_deal", {})
    
    if st.button("⬅ Voltar"):
        st.session_state.enrich_result = None
        st.rerun()
        
    st.header("Resultados do Enriquecimento")
    st.divider()
    
    # --- Enriched Ata (Top Expander) ---
    enriched_ata = result.get("enriched_ata", "Nenhuma ata gerada.")
    
    with st.expander("📝 Ata Enriquecida Completa", expanded=False):
        # Render direct markdown to respect the beauty of the text
        st.markdown(enriched_ata)
        st.write("")
        
        # Provide a discrete copy button via expander containing the raw formatted code
        with st.expander("Copiar Texto Original (Markdown)", expanded=False):
            st.code(enriched_ata, language="markdown")
            
    st.write("")
    st.write("")
    
    # --- Section 1: Problem & Key Insights ---
    mapeamento_dict = result.get("mapeamento", {})
    
    st.markdown("### Contexto e Desafio")
    col_prob, col_insights = st.columns(2)
    
    with col_prob:
        st.markdown(f"""
        <div class="metric-card-black">
            <h4 style="margin-top:0;">🔍 Problema Técnico</h4>
            <p>{mapeamento_dict.get('problema_tecnico', 'Não informado')}</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col_insights:
        ja_mapeado = mapeamento_dict.get('ja_mapeado', [])
        map_html = "".join([f"<li>✅ {item}</li>" for item in ja_mapeado]) if ja_mapeado else "<li>Nenhuma informação confirmada.</li>"
        
        st.markdown(f"""
        <div class="metric-card-black">
            <h4 style="margin-top:0;">🎯 Key Insights (Já Mapeados)</h4>
            <ul style="padding-left: 20px; line-height: 1.6;">
                {map_html}
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    st.write("")
    st.write("")
    
    # --- Section 2 & 3: Recommended Services & Missing Aspects (Merged) ---
    st.markdown("### Serviços Recomendados")
    services_list = result.get("recommended_services", [])
    
    if services_list:
        for i, serv in enumerate(services_list):
            st.markdown(f"""
            <div class="metric-card-blue" style="margin-bottom: 16px;">
                <h4 style="margin-top:0; color: #60a5fa; font-weight: 500; letter-spacing: -0.01em;">🚀 {serv.get('title', 'Serviço')}</h4>
                <p style="font-size: 0.95rem; color: #cbd5e1; line-height: 1.5; margin-bottom: 0;">{serv.get('desc', '')}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Access "falta_mapear" directly from the service object
            falta_mapear = serv.get('falta_mapear', [])
            if falta_mapear:
                with st.expander(f"🚨 O que falta mapear para este serviço?", expanded=False):
                    for item in falta_mapear:
                        st.markdown(f"- {item}")
    else:
        st.info("Nenhum serviço recomendado identificado.")
        
    st.write("")
    st.write("")

    # --- Section 4: Pontos de Atenção & Other Points ---
    col_attn, col_outros = st.columns(2)
    
    with col_attn:
        pontos_atencao = mapeamento_dict.get('pontos_atencao', [])
        attn_html = "".join([f"<li>{item}</li>" for item in pontos_atencao]) if pontos_atencao else "<li>Nenhum ponto de atenção identificado.</li>"
        
        st.markdown(f"""
        <div class="metric-card-yellow">
            <h4 style="margin-top:0; color: #facc15;">⚠️ Pontos de Atenção</h4>
            <ul style="padding-left: 20px; line-height: 1.6;">
                {attn_html}
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with col_outros:
        st.markdown(f"""
        <div class="metric-card-black">
            <h4 style="margin-top:0; margin-bottom:16px; font-weight: 500;">📋 Outros Detalhes</h4>
            <ul style="padding-left: 20px; line-height: 1.8; color: #e2e8f0; margin: 0;">
                <li><span style="color:#94a3b8;">Orçamento:</span> <b>{mapeamento_dict.get('orcamento', 'N/A')}</b></li>
                <li><span style="color:#94a3b8;">Prazo:</span> <b>{mapeamento_dict.get('prazo', 'N/A')}</b></li>
                <li><span style="color:#94a3b8;">Setor:</span> <b>{mapeamento_dict.get('setor_empresa', 'N/A')}</b></li>
                <li><span style="color:#94a3b8;">Volume de Dados:</span> <b>{mapeamento_dict.get('volume_dados', 'N/A')}</b></li>
                <li><span style="color:#94a3b8;">Maturidade:</span> <b>{mapeamento_dict.get('maturidade_dados', 'N/A')}</b></li>
                <li><span style="color:#94a3b8;">Tech Stack:</span> <b>{mapeamento_dict.get('tech_stack_atual', 'N/A')}</b></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    # --- Section 5: Similar Proposals ---
    st.markdown("### Casos Análogos / Propostas Similares")
    propostas = result.get("similar_proposals", [])
    
    if not propostas:
        st.info("Nenhuma proposta similar encontrada no banco histórico.")
    else:
        # Renderize one item per row inside an expander (expands to full line width)
        st.write("")
        for prop in propostas[:3]:
            with st.expander(f"📄 {prop.get('title', 'Sem Título')}", expanded=False):
                st.write(f"**Portfólios:** {prop.get('portfoliums', 'N/A')}")
                st.write(f"**Problema:** {prop.get('problem', 'N/A')}")
                st.write(f"**Solução:** {prop.get('solution', 'N/A')}")
                st.write(f"**Dimensionamento:** {prop.get('dimensioning', 'N/A')}")
                if prop.get('link'):
                    st.markdown(f"[↗ Visualizar Proposta Original]({prop['link']})")

    st.divider()
    

    # Export Button to Pipedrive
    if st.button("Enviar para Pipedrive", use_container_width=True, type="primary"):
        deal_id = deal.get("id")
        if not deal_id:
            st.error("ID do card não encontrado.")
            return
            
        with st.spinner("Enviando notas para o Pipedrive..."):
            try:
                # Compile Enriched Ata
                api.add_deal_note(deal_id, f"<h1>Ata Enriquecida pela IA</h1><br/><pre>{enriched_ata}</pre>")
                
                # Compile Mapeamento
                map_html = "<h1>Mapeamento (IA)</h1><br/><ul>"
                for k, v in mapeamento_dict.items():
                    map_html += f"<li><b>{k.replace('_', ' ').capitalize()}</b>: {v}</li>"
                map_html += "</ul><br/><b>Serviços recomendados:</b><ul>"
                for serv in services_list:
                    map_html += f"<li>{serv.get('title')} - {serv.get('desc')}</li>"
                    falta_mapear = serv.get('falta_mapear', [])
                    if falta_mapear:
                        map_html += "<ul>"
                        for item in falta_mapear:
                            map_html += f"<li>Falta Mapear: {item}</li>"
                        map_html += "</ul>"
                map_html += "</ul>"
                api.add_deal_note(deal_id, map_html)
                
                # Compile Propostas Similares
                prop_html = "<h1>Propostas Similares Encontradas (IA)</h1><br/>"
                for prop in propostas:
                    prop_html += f"<h3>{prop.get('title')}</h3>"
                    prop_html += f"<ul><li><b>Problema:</b> {prop.get('problem')}</li>"
                    prop_html += f"<li><b>Solução:</b> {prop.get('solution')}</li>"
                    prop_html += f"<li><b>Link:</b> <a href='{prop.get('link')}'>Ver Proposta</a></li></ul><hr/>"
                api.add_deal_note(deal_id, prop_html)
                
                st.success("Tudo enviado para o Pipedrive com sucesso!")
            except Exception as e:
                st.error(f"Erro ao exportar para o Pipedrive: {e}")

if st.session_state.get("enrich_result"):
    render_page_3()
elif st.session_state.get("selected_deal") is None:
    render_page_1()
else:
    render_page_2()

