# **Complete guide to&#x20;**`scipy.integrate.solve_ivp`

`solve_ivp` is one of the most useful tools in SciPy for solving differential equations numerically. It is particularly useful in physics, where you often have equations describing how a system changes over time.

The most important thing to understand is that `solve_ivp`**&#x20;solves a system of first-order differential equations given initial conditions.**

We'll build up from the mathematics, then translate it into Python.

## **1. What problem does&#x20;**`solve_ivp`**&#x20;solve?**

Suppose you have a differential equation:

\\[ \frac{dy}{dt}=f(t,y) \\]

You know the initial value:

\\[ y(t_0)=y_0 \\]

You want to find \\(y(t)\\) at later times.

For example, consider an object falling under gravity:

\\[ \frac{dv}{dt}=-g \\]

\\[ \frac{dx}{dt}=v \\]

Suppose we know that initially:

\\[ x(0)=100,\qquad v(0)=0 \\]

We want to find the position and velocity at any later time.

This is an **initial-value problem (IVP)**.

**The basic idea**

**Differential equations**

How does each variable change?

**Initial conditions**

What are the starting values?

`solve_ivp`

Numerically calculates the evolution over time.

**Numerical solution**

Values of your variables at different times.

The solver does not need you to find an analytical solution. It approximates the solution by taking small numerical steps.

## **2. Understanding the function&#x20;**`solve_ivp`

The basic syntax is:

```
from scipy.integrate import solve_ivpsolution = solve_ivp(    fun,    t_span,    y0)
```

There are three essential arguments.

| Argument | Meaning                                   |
| -------- | ----------------------------------------- |
| `fun`    | Function describing the derivatives       |
| `t_span` | Start and end time                        |
| `y0`     | Initial values of all dependent variables |

Let's understand each one.

### **A.&#x20;**`fun`**: the differential equations**

This is the most important part.

SciPy expects a function with the following structure:

```
def equations(t, y):    ...    return derivatives
```

The arguments are:

- `t`: The current time.
- `y`: An array containing the current values of your dependent variables.

The function must return the derivatives of those variables, in the same order.

For example, suppose:

\\[ \begin{aligned} \frac{dx}{dt}&=v\\\ \frac{dv}{dt}&=-g \end{aligned} \\]

We write:

```
def equations(t, y):    x, v = y    dx = v    dv = -9.82    return [dx, dv]
```

Notice something important:

We unpack `y` into `x` and `v`, calculate their derivatives, and return those derivatives in the same order.

**The ordering must always match**

**Input&#x20;**`y`

`[x, v]`

**Output**

`[dx/dt, dv/dt]`

The first derivative belongs to the first variable, the second derivative to the second variable, and so on.

You can call these variables anything you like. The important thing is the ordering.

### **B.&#x20;**`t_span`**: the time interval**

```
t_span = (0, 10)
```

This tells the solver to calculate the solution from \\(t=0\\) to \\(t=10\\) seconds.

It does **not** mean that the solver necessarily takes steps of one second. The solver chooses its own step sizes depending on the numerical method and accuracy settings.

### **C.&#x20;**`y0`**: initial conditions**

```
y0 = [100, 0]
```

This represents:

\\[ x(0)=100,\qquad v(0)=0 \\]

Again, the order must match the order you use inside `equations`.

So the complete example is:

```
import numpy as npfrom scipy.integrate import solve_ivpg = 9.82def equations(t, y):    x, v = y    dx = v    dv = -g    return [dx, dv]solution = solve_ivp(    equations,    (0, 10),    [100, 0])
```

That's a complete numerical solution of the falling-object problem.

## **3. Converting second-order differential equations**

This is particularly important for physics problems.

`solve_ivp` needs first-order equations. But physics frequently gives us second-order equations, such as:

\\[ \frac{d^2x}{dt^2}=-g \\]

The solution is to introduce a new variable.

Define:

\\[ v=\frac{dx}{dt} \\]

This means:

\\[ \begin{aligned} \frac{dx}{dt}&=v\\\ \frac{dv}{dt}&=-g \end{aligned} \\]

Now we have two first-order differential equations!

In Python:

```
def equations(t, y):    x, v = y    dx = v    dv = -g    return [dx, dv]
```

This generalizes to essentially any second-order equation:

\\[ \boxed{x''=f(t,x,x')} \\]

Introduce:

\\[ y_1=x,\qquad y_2=x' \\]

Then:

\\[ \begin{aligned} y_1'&=y_2\\\ y_2'&=f(t,y_1,y_2) \end{aligned} \\]

**The general rule:** Every second-order differential equation can be converted into two first-order equations by introducing a new variable for the first derivative.

For a system with several second-order equations, you simply introduce a velocity variable for each one.

## **4. Understanding the solution object**

When you run:

```
solution = solve_ivp(equations, (0, 10), [100, 0])
```

`solution` is not just an array. It is an object containing several useful things.

These are the most important attributes:

| Attribute           | Meaning                                   |
| ------------------- | ----------------------------------------- |
| `solution.t`        | Time values                               |
| `solution.y`        | Values of all dependent variables         |
| `solution.success`  | Whether the solver successfully completed |
| `solution.message`  | Explanation of the solver result          |
| `solution.nfev`     | Number of function evaluations            |
| `solution.sol`      | Continuous numerical solution, if enabled |
| `solution.t_events` | Times at which events occurred            |
| `solution.y_events` | State values at those events              |

### **A. Accessing the results**

Remember our example:

```
def equations(t, y):    x, v = y    return [v, -g]
```

The result contains two variables: position and velocity.

```
t = solution.tx = solution.y[0]v = solution.y[1]
```

Why does this work?

Think of `solution.y` as a matrix:

\\[ \text{solution.y}= \begin{bmatrix} x(t_0)&x(t_1)&x(t_2)&\cdots\\\ v(t_0)&v(t_1)&v(t_2)&\cdots \end{bmatrix} \\]

The first row contains the position, and the second contains the velocity.

Therefore:

```
solution.y[0]       # Position at every timesolution.y[1]       # Velocity at every timesolution.y[:, 0]    # All initial valuessolution.y[:, -1]   # All final values
```

This indexing is worth remembering because you will use it constantly.

### **B. Understanding&#x20;**`t_eval`

By default, `solve_ivp` chooses its own time points.

Sometimes you want the solution at specific times, for example 1000 equally spaced time points.

Use `t_eval`:

```
t_eval = np.linspace(0, 10, 1000)solution = solve_ivp(    equations,    (0, 10),    [100, 0],    t_eval=t_eval)
```

Now:

```
solution.t
```

contains your 1000 requested time points.

And:

```
solution.y
```

contains the corresponding numerical values.

**Important distinction:** `t_eval` does not force the solver to take 1000 integration steps. It only specifies where you want the results stored. The solver still chooses its internal steps adaptively.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.scipy.org\&sz=32)

SciPy v1.18.0 Manual+1



### **C. Plotting the solution**

This is often the easiest way to understand what is happening physically.

```
import matplotlib.pyplot as pltplt.plot(solution.t, solution.y[0], label="Position")plt.plot(solution.t, solution.y[1], label="Velocity")plt.xlabel("Time (s)")plt.grid()plt.legend()plt.show()
```

For different variables with different units or scales, it is often clearer to use separate plots:

```
fig, ax = plt.subplots(2, 1)ax[0].plot(solution.t, solution.y[0])ax[0].set_ylabel("Position (m)")ax[0].grid()ax[1].plot(solution.t, solution.y[1])ax[1].set_ylabel("Velocity (m/s)")ax[1].set_xlabel("Time (s)")ax[1].grid()plt.tight_layout()plt.show()
```

## **5. Numerical accuracy and step sizes**

This is where you start controlling how accurately SciPy solves your equations.

There are three particularly useful parameters.

### **A.&#x20;**`rtol`**: relative tolerance**

```
rtol=1e-8
```

This controls the relative error allowed by the solver's local error estimate.

Smaller `rtol` means stricter accuracy requirements.

### **B.&#x20;**`atol`**: absolute tolerance**

```
atol=1e-10
```

This controls the absolute component of the error tolerance.

SciPy combines the two approximately as:

\\[ \text{error tolerance} = \text{atol}+\text{rtol}|y| \\]

This matters because relative errors alone become problematic when a variable approaches zero.

For example, consider an angular velocity that becomes zero at the turning point of an oscillation. The absolute tolerance still provides an error scale there.

### **C.&#x20;**`max_step`**: maximum integration step**

```
max_step=0.01
```

This limits how far the solver can advance in one internal step.

A smaller step can help resolve rapid changes and repeated events.

It does not directly guarantee a specific accuracy. That is primarily controlled by `rtol` and `atol`.

A typical physics simulation might look like this:

```
solution = solve_ivp(    equations,    (0, 10),    y0,    rtol=1e-9,    atol=1e-11,    max_step=0.01)
```

You generally do not need extremely strict tolerances for every problem. Start with the defaults and tighten them when accuracy matters.

The official SciPy documentation explains the error control and solver settings in more detail.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.scipy.org\&sz=32)

SciPy v1.18.0 Manual



## **6. Finding specific points using events**

This is one of the most powerful features of `solve_ivp`.

Suppose you have a falling object and want to find exactly when it reaches the ground.

You could simulate the motion and search through the resulting position array for the first value that is negative.

But that only gives you an approximate crossing time based on the stored data points.

Instead, use **events**.

An event is a function that becomes zero when something interesting happens.

For example, if:

\\[ x(t)=\text{height} \\]

then reaching the ground means:

\\[ x(t)=0 \\]

We define:

```
def ground(t, y):    x, v = y    return x
```

The solver looks for the point where this function crosses zero.

We pass it into `solve_ivp`:

```
solution = solve_ivp(    equations,    (0, 10),    [100, 0],    events=ground)
```

We can access the event time with:

```
print(solution.t_events)
```

And the state at the event with:

```
print(solution.y_events)
```

### **A. Controlling event direction**

There are two more properties you should know.

```
ground.direction = -1
```

This means we only detect crossings from positive to negative.

There are three possibilities:

| Direction | Meaning              |
| --------- | -------------------- |
| `-1`      | Positive to negative |
| `+1`      | Negative to positive |
| `0`       | Either direction     |

This is useful because sometimes a system crosses the same position multiple times.

### **B. Stopping the simulation at an event**

You can also tell the solver to stop when an event occurs:

```
ground.terminal = True
```

Now the solver terminates at the first qualifying crossing.

For example:

```
def ground(t, y):    return y[0]ground.direction = -1ground.terminal = Truesolution = solve_ivp(    equations,    (0, 100),    [100, 0],    events=ground)impact_time = solution.t_events[0][0]
```

Notice that `t_events` is a list of arrays because you can supply multiple event functions. The first `[0]` selects the first event function; the second `[0]` selects its first occurrence.

**One limitation:** Event detection normally relies on detecting a sign change over an integration step. Multiple crossings inside one step can be missed, so choose an appropriate `max_step` when tracking rapidly recurring events.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.scipy.org\&sz=32)

SciPy v1.18.0 Manual+1



## **7. Finding values at arbitrary times with dense output**

Sometimes you don't know beforehand which times you want to examine.

For example, you might want the position at \\(t=3.14159\\) seconds, even though that time wasn't included in `t_eval`.

You can use:

```
solution = solve_ivp(    equations,    (0, 10),    y0,    dense_output=True)
```

Then:

```
values = solution.sol(3.14159)
```

This returns the numerical solution at the requested time.

For example:

```
x, v = solution.sol(3.14159)
```

You can also evaluate many times simultaneously:

```
times = np.linspace(0, 10, 1000)values = solution.sol(times)x = values[0]v = values[1]
```

The distinction:

- `t_eval`: Specify the times at which you want results stored.
- `dense_output`: Obtain a continuous interpolating solution that you can evaluate at arbitrary times within the integration interval.

You don't need both, although they can be used together.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.scipy.org\&sz=32)

SciPy v1.18.0 Manual+1



## **8. Choosing a numerical method**

`solve_ivp` has multiple numerical integration methods.

You will encounter these names:

| Method   | When to use it                                                                          |
| -------- | --------------------------------------------------------------------------------------- |
| `RK45`   | General-purpose default. Good starting point for most ordinary physics problems.        |
| `RK23`   | Another explicit Runge-Kutta method, with lower order.                                  |
| `DOP853` | Explicit high-order method, useful when you want high precision for non-stiff problems. |
| `Radau`  | Implicit method suitable for stiff problems.                                            |
| `BDF`    | Implicit method suitable for stiff problems.                                            |
| `LSODA`  | Automatically switches between non-stiff and stiff methods.                             |

You select a method with:

```
solution = solve_ivp(    equations,    (0, 10),    y0,    method="RK45")
```

For most of your introductory physics exercises, simply use the default `RK45`.

You don't need to understand the internal numerical algorithms to use `solve_ivp` effectively.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.scipy.org\&sz=32)

SciPy v1.18.0 Manual+1



## **9. Passing additional parameters**

So far, we have used constants defined outside our differential equation function.

For larger projects, you might want to pass parameters directly.

For example:

```
def equations(t, y, g):    x, v = y    dx = v    dv = -g    return [dx, dv]
```

Now pass the additional argument using `args`:

```
solution = solve_ivp(    equations,    (0, 10),    [100, 0],    args=(9.82,))
```

Notice the comma in `(9.82,)`. This makes it a tuple containing one element.

You can pass multiple parameters:

```
def equations(t, y, g, k, m):    x, v = y    dx = v    dv = -g - (k/m)*x    return [dx, dv]solution = solve_ivp(    equations,    (0, 10),    [1, 0],    args=(9.82, 5, 2))
```

The parameter order in `args` must match the order in your function definition.

One detail: when using `args`, any event functions must also accept the additional arguments.

An alternative is to define constants outside the function, as we did earlier. Both approaches are perfectly valid.

## **10. Complete example: your ruler oscillation**

Let's put everything together using the exact problem you started with.

We have:

\\[ \begin{aligned} \frac{d\theta}{dt}&=\omega\\\ \frac{d\omega}{dt}&=-\frac{3g}{2l}\sin\theta \end{aligned} \\]

Given:

\\[ g=9.82,\quad l=1.00,\quad \theta_0=45^\circ \\]

Our initial conditions are:

\\[ \theta(0)=\frac{\pi}{4},\qquad \omega(0)=0 \\]

### **Step 1: Define the equations**

```
import numpy as npfrom scipy.integrate import solve_ivpimport matplotlib.pyplot as pltg = 9.82l = 1.00def equations(t, y):    theta, omega = y    dtheta = omega    domega = -(3*g/(2*l)) * np.sin(theta)    return [dtheta, domega]
```

### **Step 2: Define initial conditions**

```
theta0 = np.deg2rad(45)omega0 = 0y0 = [theta0, omega0]
```

`np.deg2rad` converts degrees to radians.

### **Step 3: Define an event**

We want to detect when the ruler passes through its equilibrium position while moving in the negative direction.

That means:

\\[ \theta=0,\qquad \omega<0 \\]

```
def zero_crossing(t, y):    return y[0]zero_crossing.direction = -1
```

### **Step 4: Solve the equations**

```
solution = solve_ivp(    equations,    (0, 3.5),    y0,    t_eval=np.linspace(0, 3.5, 1000),    events=zero_crossing,    max_step=0.01,    rtol=1e-9,    atol=1e-11)
```

### **Step 5: Extract the period**

We start at the maximum angular displacement.

The first time the ruler passes through equilibrium is one-quarter of a complete oscillation.

Therefore:

\\[ T=4t\_{\text{quarter}} \\]

In Python:

```
quarter_period = solution.t_events[0][0]T = 4 * quarter_periodprint("Quarter period:", quarter_period)print("Oscillation period:", T)
```

Numerical result

Oscillation period

# **1.70255 s**

Numerical result using solve_ivp

### **Step 6: Plot the oscillation**

```
theta = solution.y[0]omega = solution.y[1]t = solution.tplt.plot(t, theta)plt.xlabel("Time (s)")plt.ylabel("Angle (rad)")plt.title("Ruler oscillation")plt.grid()plt.show()
```

You should see a periodic oscillation between approximately \\(+45^\circ\\) and \\(-45^\circ\\).

The interesting thing is that we never explicitly calculated the angular velocity as a function of angle. We simply gave SciPy the original differential equations and let it simulate the motion.

## **11. Common mistakes and how to avoid them**

These are the things I would pay particular attention to when using `solve_ivp`.

| Mistake                                                | Correct approach                                |
| ------------------------------------------------------ | ----------------------------------------------- |
| Returning `[x, v]` from the function                   | Return `[dx/dt, dv/dt]`                         |
| Forgetting to unpack `y` correctly                     | Keep the ordering consistent everywhere         |
| Using degrees in `np.sin()`                            | Convert angles to radians                       |
| Assuming `t_eval` controls step size                   | Use `max_step` to limit internal steps          |
| Assuming `solution.y[0]` is the first column           | It is the first variable at all requested times |
| Searching through arrays for an exact event            | Use `events`                                    |
| Forgetting initial conditions                          | Supply every state variable in `y0`             |
| Assuming smaller `max_step` always means more accuracy | Control accuracy using `rtol` and `atol` too    |

### **A useful mental model**

Whenever you encounter a physics problem involving differential equations, think about these four questions:

1. **What are my state variables?** For example, position and velocity.
2. **How does each state variable change?** These are the derivatives.
3. **What are the initial conditions?** These form `y0`.
4. **What do I want to extract?** A plot, a final value, a period, an event time, etc.

Once you can answer these four questions, translating the problem into `solve_ivp` is mostly mechanical.

# **12.&#x20;**`solve_ivp`**&#x20;cheatsheet**

Here's a compact reference you can keep in your physics or Python notes.

## **Basic structure**

```
import numpy as npfrom scipy.integrate import solve_ivpdef equations(t, y):    # Unpack state variables    x, v = y    # Calculate derivatives    dx = v    dv = -9.82    return [dx, dv]# Initial conditionsy0 = [100, 0]# Solvesolution = solve_ivp(    equations,    (0, 10),    y0)
```

## **Function arguments**

| Argument       | Description                                   |
| -------------- | --------------------------------------------- |
| `fun`          | Differential equation function                |
| `t_span`       | `(start_time, end_time)`                      |
| `y0`           | Initial values                                |
| `method`       | Numerical integration method                  |
| `t_eval`       | Specific times at which to store results      |
| `dense_output` | Enables continuous solution interpolation     |
| `events`       | Functions that detect specific events         |
| `args`         | Additional parameters passed to the equations |
| `rtol`         | Relative error tolerance                      |
| `atol`         | Absolute error tolerance                      |
| `max_step`     | Maximum internal step size                    |
| `first_step`   | Initial internal step size                    |

## **Accessing results**

| Expression          | Description                                |
| ------------------- | ------------------------------------------ |
| `solution.t`        | Time array                                 |
| `solution.y[0]`     | First dependent variable                   |
| `solution.y[1]`     | Second dependent variable                  |
| `solution.y[:, 0]`  | All initial values                         |
| `solution.y[:, -1]` | All final values                           |
| `solution.success`  | Whether integration succeeded              |
| `solution.message`  | Solver status message                      |
| `solution.nfev`     | Number of function evaluations             |
| `solution.sol(t)`   | Evaluate interpolated solution at time `t` |
| `solution.t_events` | Event occurrence times                     |
| `solution.y_events` | State values at events                     |

## **Common patterns**

**1. Solve with specified output times**

```
t_eval = np.linspace(0, 10, 500)solution = solve_ivp(    equations, (0, 10), y0,    t_eval=t_eval)
```

**2. Solve with stricter accuracy**

```
solution = solve_ivp(    equations, (0, 10), y0,    rtol=1e-9,    atol=1e-11,    max_step=0.01)
```

**3. Detect an event**

```
def event(t, y):    return y[0]event.direction = -1event.terminal = Truesolution = solve_ivp(    equations, (0, 10), y0,    events=event)event_time = solution.t_events[0][0]
```

**4. Evaluate at arbitrary times**

```
solution = solve_ivp(    equations, (0, 10), y0,    dense_output=True)values = solution.sol(2.5)
```

**5. Pass additional parameters**

```
def equations(t, y, g):    x, v = y    return [v, -g]solution = solve_ivp(    equations, (0, 10), y0,    args=(9.82,))
```

**6. Plot a solution**

```
import matplotlib.pyplot as pltplt.plot(solution.t, solution.y[0])plt.xlabel("Time")plt.ylabel("Variable")plt.grid()plt.show()
```

## **Second-order equation conversion**

Given:

\\[ x''=f(t,x,x') \\]

Introduce:

\\[ y_1=x,\qquad y_2=x' \\]

Then:

\\[ \begin{aligned} y_1'&=y_2\\\ y_2'&=f(t,y_1,y_2) \end{aligned} \\]

In Python:

```
def equations(t, y):    x, v = y    dx = v    dv = f(t, x, v)    return [dx, dv]
```

## **Quick reference: which feature do I need?**

| What you want                    | Use                     |
| -------------------------------- | ----------------------- |
| Simulate a differential equation | `solve_ivp`             |
| Specify output time points       | `t_eval`                |
| Control numerical accuracy       | `rtol`, `atol`          |
| Limit integration step size      | `max_step`              |
| Detect when something happens    | `events`                |
| Stop at a specific event         | `event.terminal = True` |
| Detect crossing direction        | `event.direction`       |
| Evaluate between stored points   | `dense_output=True`     |
| Pass physical constants          | `args`                  |
| Plot the solution                | `matplotlib`            |
| Select numerical algorithm       | `method`                |

## **13. Practice: test your understanding**

I'd recommend trying these three exercises without looking back at the examples.

**Knowledge check**

0/3 answered

**1. A spring-mass system follows x'' = -(k/m)x. What should the state vector contain?**

[x]

[x, v]

[x, v, a]

**2. You want the solution stored at exactly 200 equally spaced times. Which parameter do you use?**

max_step=200

t_eval=np.linspace(...)

rtol=200

**3. You want to find the exact time when a falling object crosses the ground downwards. What is the best approach?**

Search solution.y for a negative value

Use an event function with direction=-1

Use t_eval with only two points

Check answers

**My recommendation for learning this:** Focus especially on sections 1–4, 6 and 10. Once you understand how to represent a physical system as a vector of state variables and return its derivatives, you can solve a surprisingly large range of physics problems with `solve_ivp`.

For reference, the [official SciPy solve_ivp documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html?highlight=solve_ivp\&utm_source=chatgpt.com) contains all parameters and more advanced examples.