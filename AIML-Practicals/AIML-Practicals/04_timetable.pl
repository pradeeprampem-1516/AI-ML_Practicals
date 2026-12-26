% Practical 4: College timetable knowledge base
% class(Day, Time, Subject, Faculty, Room)

class(monday,    '09:00', ai,      sharma, room101).
class(monday,    '10:00', dbms,    verma,  room102).
class(tuesday,   '09:00', python,  gupta,  lab1).
class(tuesday,   '11:00', ai,      sharma, lab2).
class(wednesday, '10:00', maths,   singh,  room101).

teaches(Faculty, Subject) :- class(_, _, Subject, Faculty, _).
room_of(Subject, Day, Room) :- class(Day, _, Subject, _, Room).

main :-
    writeln('Subjects taught by sharma:'),
    setof(S, teaches(sharma, S), Subjects), writeln(Subjects),
    writeln('Classrooms for AI:'),
    forall(room_of(ai, D, R), format('~w: ~w~n', [D, R])),
    writeln('Monday timetable:'),
    forall(class(monday, T, Sub, Fac, Rm),
           format('~w  ~w  ~w  ~w~n', [T, Sub, Fac, Rm])).

:- initialization(main).
