from pulp import LpMaximize, LpProblem, LpVariable, LpStatus

def solve_optimization(data):
    # Extract input parameters
    profit_A = data["profit_A"]
    profit_B = data["profit_B"]
    machine_hours = data["machine_hours"]
    labor_hours = data["labor_hours"]

    machine_A = data["machine_A"]
    machine_B = data["machine_B"]
    labor_A = data["labor_A"]
    labor_B = data["labor_B"]

    # Define LP model
    model = LpProblem("Product_Mix_Optimization", LpMaximize)

    A = LpVariable("Product_A", lowBound=0)
    B = LpVariable("Product_B", lowBound=0)

    # Objective function
    model += profit_A * A + profit_B * B

    # Constraints
    model += machine_A * A + machine_B * B <= machine_hours
    model += labor_A * A + labor_B * B <= labor_hours

    # Solve
    model.solve()

    return {
        "status": LpStatus[model.status],
        "Product_A": A.varValue,
        "Product_B": B.varValue,
        "max_profit": profit_A * A.varValue + profit_B * B.varValue
    }
