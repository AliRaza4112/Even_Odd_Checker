
import streamlit as st
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Even / Odd / Neither Checker", layout="centered")

st.title(" Even / Odd / Neither — Function Checker (Streamlit)")
st.write("Enter a function of x (e.g. x**2, x**3 + 1, sin(x), abs(x)).")

# Input
func_input = st.text_input("Enter f(x):", value="x**2")

# Symbol
x = sp.Symbol('x')

def check_even_odd(expr):
    try:
        f = sp.simplify(expr)
        f_neg = sp.simplify(f.subs(x, -x))

        if sp.simplify(f - f_neg) == 0:
            return "even"
        elif sp.simplify(f + f_neg) == 0:
            return "odd"
        else:
            return "neither"
    except Exception:
        return "error"

def safe_lambdify(expr):
    try:
        return sp.lambdify(x, expr, modules=["numpy", {"Abs": np.abs}])
    except Exception:
        return None

# Process Input
if st.button("Check"):
    try:
        expr = sp.sympify(func_input)

        st.latex("f(x) = " + sp.latex(expr))

        expr_simpl = sp.simplify(expr)
        expr_neg = sp.simplify(expr_simpl.subs(x, -x))

        st.latex("f(-x) = " + sp.latex(expr_neg))

        result = check_even_odd(expr_simpl)

        if result == "even":
            st.success("✅ The function is *EVEN* (f(x) = f(-x)).")
        elif result == "odd":
            st.info("🌀 The function is *ODD* (f(-x) = -f(x)).")
        else:
            st.warning("⚠ The function is *NEITHER* even nor odd.")

        # Plot function
        f_num = safe_lambdify(expr_simpl)

        if f_num is not None:
            xs = np.linspace(-10, 10, 400)
            with np.errstate(all="ignore"):
                ys = f_num(xs)

            ys = np.array(ys, dtype=float)

            if np.isfinite(ys).any():
                fig, ax = plt.subplots()
                ax.plot(xs, ys, linewidth=2)
                ax.axhline(0, linewidth=1)
                ax.axvline(0, linewidth=1)
                ax.set_xlim(-10, 10)
                ax.set_xlabel("x")
                ax.set_ylabel("f(x)")
                st.pyplot(fig)
            else:
                st.info("Plot not available for this function.")
        else:
            st.info("Plot not available for this input.")

    except Exception as e:
        st.error(f"Error: {e}")
