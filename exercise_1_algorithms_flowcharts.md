# Week 1 — Exercise 1: Algorithms and Flowcharts

This document contains the step-by-step **algorithm** and **flowchart** for each problem in Exercise 1.

*(Flowchart notation: `([...])` = Start/End, `[/.../]` = Input/Output, `[...]` = Process, `{...}` = Decision)*

---

## 1. Temperature (Celsius to Fahrenheit)

**Problem:** Read a temperature in Celsius and print it in Fahrenheit (`F = 9/5 × C + 32`).

### Algorithm
1. **Start**
2. Read the temperature in Celsius (`C`).
3. Calculate `F = (9 / 5) * C + 32`.
4. Print `F`.
5. **End**

### Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read C"/]
    B --> C["F = (9 / 5) * C + 32"]
    C --> D[/"Print F"/]
    D --> E(["End"])
```

---

## 2. Rectangle (Area and Perimeter)

**Problem:** Read the length and width, then print the area and the perimeter.

### Algorithm
1. **Start**
2. Read `length` and `width`.
3. Calculate `area = length * width`.
4. Calculate `perimeter = 2 * (length + width)`.
5. Print `area` and `perimeter`.
6. **End**

### Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read length, width"/]
    B --> C["area = length * width"]
    C --> D["perimeter = 2 * (length + width)"]
    D --> E[/"Print area, perimeter"/]
    E --> F(["End"])
```

---

## 3. Pass or Fail

**Problem:** Read a student's mark and print `"Pass"` if it is 50 or more, otherwise `"Fail"`.

### Algorithm
1. **Start**
2. Read the student's `mark`.
3. If `mark >= 50`:
   - Print `"Pass"`.
4. Else:
   - Print `"Fail"`.
5. **End**

### Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read mark"/]
    B --> C{"mark >= 50?"}
    C -- Yes --> D[/"Print 'Pass'"/]
    C -- No --> E[/"Print 'Fail'"/]
    D --> F(["End"])
    E --> F
```

---

## 4. Largest of Three Numbers

**Problem:** Read three numbers and print the largest one.

### Algorithm
1. **Start**
2. Read three numbers: `a`, `b`, and `c`.
3. Set `largest = a`.
4. If `b > largest`:
   - Set `largest = b`.
5. If `c > largest`:
   - Set `largest = c`.
6. Print `largest`.
7. **End**

### Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read a, b, c"/]
    B --> C["largest = a"]
    C --> D{"b > largest?"}
    D -- Yes --> E["largest = b"]
    D -- No --> F{"c > largest?"}
    E --> F
    F -- Yes --> G["largest = c"]
    F -- No --> H[/"Print largest"/]
    G --> H
    H --> I(["End"])
```
