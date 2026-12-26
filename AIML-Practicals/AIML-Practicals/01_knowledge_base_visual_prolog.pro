/* Practical 1 - classic Visual Prolog 5.2 syntax */
DOMAINS
    name = symbol

PREDICATES
    nondeterm enrolled(name, name)

CLAUSES
    enrolled(rahul, ai).
    enrolled(rahul, dbms).
    enrolled(priya, ai).
    enrolled(aman, dbms).

GOAL
    enrolled(Student, ai).
