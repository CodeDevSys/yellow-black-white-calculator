import ast
import operator
import streamlit as st

st.set_page_config(page_title="Rechner", page_icon="🧮")

# Gelb-schwarzes Design
st.markdown(
    """
    <style>
    .stApp { background-color: #ffeb00; }
    div[data-testid="stButton"] button {
        background-color: black;
        color: #ffeb00;
        border: 0;
        font-size: 22px;
        min-height: 55px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Gelb-Schwarz-Weiß Rechner")

if "expression" not in st.session_state:
    st.session_state.expression = ""
if "message" not in st.session_state:
    st.session_state.message = ""


def calculate(expression):
    """Erlaubt nur Zahlen und die Grundrechenarten; führt keinen beliebigen Code aus."""
    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
    }

    def visit(node):
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in operators:
            return operators[type(node.op)](visit(node.left), visit(node.right))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            value = visit(node.operand)
            return value if isinstance(node.op, ast.UAdd) else -value
        raise ValueError("Ungültige Rechnung")

    return visit(ast.parse(expression, mode="eval"))


def press(button):
    if button == "C":
        st.session_state.expression = ""
        st.session_state.message = ""
    elif button == "=":
        try:
            result = calculate(st.session_state.expression)
            st.session_state.expression = str(result)
            st.session_state.message = ""
        except Exception:
            st.session_state.message = "Fehler"
    else:
        st.session_state.expression += button
        st.session_state.message = ""


st.text_input("Anzeige", value=st.session_state.expression, disabled=True)

if st.session_state.message:
    st.error(st.session_state.message)

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", "C", "=", "+"],
]

for row in buttons:
    columns = st.columns(4)
    for column, label in zip(columns, row):
        column.button(
            label,
            key=f"button_{label}_{row[0]}",
            use_container_width=True,
            on_click=press,
            args=(label,),
        )
