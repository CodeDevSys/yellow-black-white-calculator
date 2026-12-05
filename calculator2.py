import ast
import operator
import streamlit as st

st.set_page_config(page_title="Gelb-Schwarz-Weiß Rechner")

st.markdown(
    """
    <style>
    .stApp { background-color: yellow; }
    div[data-testid="stButton"] button {
        background-color: black;
        color: yellow;
        font-size: 20px;
        min-height: 55px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Gelb-Schwarz-Weiß Rechner")

if "expression" not in st.session_state:
    st.session_state.expression = ""
if "error" not in st.session_state:
    st.session_state.error = False


def calculate(expression):
    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
    }

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in allowed_operators:
            return allowed_operators[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            value = evaluate(node.operand)
            return value if isinstance(node.op, ast.UAdd) else -value
        raise ValueError("Ungültige Rechnung")

    return evaluate(ast.parse(expression, mode="eval"))


def press(button):
    if button == "C":
        st.session_state.expression = ""
        st.session_state.error = False
    elif button == "=":
        try:
            st.session_state.expression = str(calculate(st.session_state.expression))
            st.session_state.error = False
        except Exception:
            st.session_state.expression = ""
            st.session_state.error = True
    else:
        st.session_state.expression += button
        st.session_state.error = False


st.text_input("Anzeige", value=st.session_state.expression, disabled=True)

if st.session_state.error:
    st.error("Fehler")

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", "C", "=", "+"],
]

for row_index, row in enumerate(buttons):
    columns = st.columns(4)
    for column_index, (column, label) in enumerate(zip(columns, row)):
        column.button(
            label,
            key=f"button_{row_index}_{column_index}",
            use_container_width=True,
            on_click=press,
            args=(label,),
        )
