/* Practical 4 - classic Visual Prolog 5.2 syntax */
DOMAINS
    name = symbol

PREDICATES
    nondeterm class(name, name, name, name)   % day, subject, faculty, room

CLAUSES
    class(monday, ai, sharma, room101).
    class(monday, dbms, verma, room102).
    class(tuesday, python, gupta, lab1).
    class(tuesday, ai, sharma, lab2).

GOAL
    class(Day, Subject, sharma, Room).
