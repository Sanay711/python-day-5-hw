def c_to_f(c: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return c * 9 / 5 + 32

def f_to_c(f: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (f - 32) * 5 / 9

def is_light_clothes_suitable(temp_c: float) -> (bool, str):
    """
    Return (suitable, advice_str) based on Celsius.

    Light‑clothes (t‑shirt; optional shorts) typically start at ~18 °C (65 °F),
    and become even more comfortable from ~21 °C (70 °F) upward.
    For heat above ~27–30 °C (80‑85 °F), breathable fabrics and sun‑safety are advised.

    References:
    - “most people consider it t‑shirt weather when the temperature is above 65 °F (18 °C)… up to 75 °F (24 °C)”  :contentReference[oaicite:1]{index=1}  
    - Many switch to shorts with a t‑shirt at 21–27 °C (70–80 °F)  :contentReference[oaicite:2]{index=2}
    """
    if temp_c >= 27.0:
        return True, ("✅ Absolutely! This is hot enough (≥ 27 °C / ~80 °F) for light, breathable clothing—"
                      " t‑shirt and shorts would be ideal; don’t forget hydration and sun protection.")
    if temp_c >= 21.0:
        return True, ("Yes – at 21–27 °C (70–80 °F), light attire is well suited: short‑sleeves or a t‑shirt "
                      "and optionally shorts. Consider breathable materials like cotton or linen.")
    if temp_c >= 18.0:
        return True, ("Borderline‑to‑comfortable: 18–21 °C (65–70 °F) is often defined as t‑shirt temperature. "
                      "You may just manage in a t‑shirt if you're active or it's sunny, otherwise layering is wise.")
    return False, ("Probably too cool: below ~18 °C (~65 °F) means light clothes might not be ideal—"
                   " add a hoodie, sweater or layers first.")

def main():
    print("Light‑Clothes Suitability Checker")
    print("- Enter temperature with unit, e.g. “25 C” or “77 F”")
    s = input("Temperature: ").strip().lower()
    try:
        if s[-1] == 'c':
            t = float(s[:-1])
            c = t
        elif s[-1] == 'f':
            t = float(s[:-1])
            c = f_to_c(t)
        elif ' ’′"' in s:  # strip degree symbols
            t = float(s.rstrip('°c°f'))
            c = t
        else:
            t = float(s)
            c = t  # assume Celsius if unspecified
        suitable, advice = is_light_clothes_suitable(c)
        print(f"Input: {t:.1f}°{'C' if s[-1]=='c' or 'c' in s else 'C (approx)'} = {c_to_f(c):.1f}°F")
        print(advice)
    except ValueError:
        print("Sorry – couldn’t parse the temperature. Use formats like 20C or 68 F.")

if __name__ == "__main__":
    main()
