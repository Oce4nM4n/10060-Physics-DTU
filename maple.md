
# MAPLE CHEAT SHEET

## 1. Basic syntax
x := 5;
y := x^2 + 1;
eval(y);

Important:
:= assignment
= equation

## 2. Solving equations
solve(x^2-5*x+6=0, x);

solve({x+y=5, x-y=1}, {x,y});

sol := solve(x^2-5*x+6=0, x);

fsolve(sin(x)=x/2, x);
fsolve(sin(x)=x/2, x=0..10);

## 3. Substituting values
expr := m*v^2/2;
subs(m=2, v=3, expr);

## 4. Numerical evaluation
evalf(sqrt(2));
evalf(Pi,20);

## 5. Differentiation
diff(x^3+2*x, x);
diff(x^3+2*x, x$2);
diff(x^2*y + sin(y), x);
diff(x^2*y + sin(y), y);

## 6. Integration
int(x^2, x);
int(x^2, x=0..2);
evalf(int(exp(-x^2), x=0..1));

## 7. Limits
limit(sin(x)/x, x=0);
limit(1/x, x=0, left);
limit(1/x, x=0, right);

## 8. Simplification
simplify(expr);
expand((x+1)^3);
factor(x^2-5*x+6);
collect(expr,x);

## 9. Differential equations
dsolve(diff(y(x),x)=y(x));

dsolve(
{
diff(y(x),x)=y(x),
y(0)=2
},
y(x)
);

## 10. Linear algebra
with(LinearAlgebra):

A := Matrix([[1,2],[3,4]]);
v := Vector([5,6]);

A.v;
MatrixInverse(A);
Determinant(A);
Eigenvalues(A);

## 11. Plotting
plot(x^2, x=-2..2);
plot([sin(x), cos(x)], x=0..2*Pi);

plot([cos(t), sin(t), t=0..2*Pi]);

with(plots):
implicitplot(x^2+y^2=1, x=-2..2, y=-2..2);

## 12. Functions
f := x -> x^2+1;
f(3);

f := (x,y) -> x^2+y^2;
f(2,3);

## 13. Procedures
myfunc := proc(x)
    local y;
    y := x^2;
    return y+1;
end proc;

myfunc(5);

## 14. Vectors
Norm(v);
DotProduct(v1,v2);
CrossProduct(v1,v2);

## 15. Systems of ODEs
dsolve(
{
diff(x(t),t)=y(t),
diff(y(t),t)=-x(t),
x(0)=1,
y(0)=0
},
{x(t),y(t)}
);

## 16. Physics workflow
eq := v^2=v0^2+2*a*s;

solve(eq,a);
solve(eq,s);

subs(v=20,v0=5,s=10,%);
evalf(%);

## 17. Useful shortcuts
%
%%

## 18. Core commands
solve(...)
fsolve(...)
diff(...)
int(...)
limit(...)
subs(...)
evalf(...)
simplify(...)
expand(...)
factor(...)
plot(...)
with(LinearAlgebra):
Matrix(...)
Vector(...)
Determinant(...)
Eigenvalues(...)
Norm(...)
DotProduct(...)
CrossProduct(...)
dsolve(...)

