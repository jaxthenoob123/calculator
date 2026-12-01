Semmi gond, akkor kezdjük el teljesen az alapoktól! Ez egy rövid, gyakorlatias feladat: készítünk egy egyszerű kamatszámító (*Simple Interest Calculator*) szkriptet, írunk hozzá egy `README.md` fájlt, feltöltjük egy nyilvános GitHub-tárhelyre, és a tárhely URL-jét beillesztjük a beadási mezőbe.

---

### 1. lépés: Készítsd el a kamatszámítót és a `README.md` fájlt

Az egyszerű kamat képlete:

$$\text{Kamat} = \frac{P \times R \times T}{100}$$

*(ahol $P$ a tőkeösszeg, $R$ az éves kamatláb százalékban, $T$ pedig az időtartam években).*

Hozd létre a gépeden (vagy közvetlenül a GitHub felületén) az alábbi két fájlt:

#### `interest_calculator.py`

```python
def calculate_simple_interest(principal: float, rate: float, time: float) -> tuple[float, float]:
    interest = (principal * rate * time) / 100
    total = principal + interest
    return interest, total


def main() -> None:
    print("=== Simple Interest Calculator ===")
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter annual interest rate (%): "))
    time = float(input("Enter time (in years): "))

    interest, total = calculate_simple_interest(principal, rate, time)

    print(f"\nSimple Interest: {interest:.2f}")
    print(f"Total Amount: {total:.2f}")


if __name__ == "__main__":
    main()

```

#### `README.md`

```markdown
# Simple Interest Calculator

A simple command-line Python application that calculates simple interest and the total payable amount based on principal, annual interest rate, and time period in years.

## Formula

$$\text{Simple Interest} = \frac{P \times R \times T}{100}$$

- **P**: Principal amount
- **R**: Annual interest rate (in %)
- **T**: Time period (in years)

## Usage

Run the script from your terminal:

```bash
python interest_calculator.py

```

### Example

* **Principal:** 1000
* **Rate:** 5%
* **Time:** 2 years
* **Simple Interest:** 100.00
* **Total Amount:** 1100.00

```

---

### 2. lépés: Töltsd fel egy nyilvános GitHub-tárhelyre

* Jelentkezz be a GitHub-fiókodba (ha még nincs, hozz létre egyet ingyenesen a `github.com` oldalon).
* Kattints a **New repository** (új tárhely) gombra.
* Adj neki nevet (például `simple-interest-calculator`), és **válaszd a `Public` opciót** (ez kulcsfontosságú, mert a feladat nyilvános tárhelyet kér).
* Hozd létre a tárhelyet, majd töltsd fel bele a `README.md` és az `interest_calculator.py` fájlt (**Add file → Upload files**), végül kattints a **Commit changes** gombra.
* Másold ki a tárhely főoldalának URL-jét a böngésző címsorából (valami hasonló lesz: `[https://github.com/a-felhasznaloneved/simple-interest-calculator](https://github.com/a-felhasznaloneved/simple-interest-calculator)`).

---

### 3. lépés: Add be a linket a felületen

* Menj vissza a **Question 1 | URL** oldalra.
* Illeszd be a kimásolt GitHub URL-t az **Enter website URL** mezőbe.
* Kattints a **Next Question →** gombra, és haladj tovább a következő feladatra.

Van már GitHub-fiókod, vagy szívesebben írnád a kódot más nyelvben (például JavaScriptben)?

```
