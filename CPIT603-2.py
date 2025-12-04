import gurobipy as gp
from gurobipy import GRB

# Initialize model
m = gp.Model('assign_Technician_to_job')
Solution = {}
# Data
Technicians = ['T1', 'T2', 'T3', 'T4']
jobs = ['J1', 'J2', 'J3', 'J4']
cost_coeff = [[9, 7, 4, 8], [6, 5, 7, 6], [4, 8, 5, 7], [7, 6, 6, 5]]

# Add decision variables
Technician_job = m.addVars(Technicians, jobs, vtype=GRB.BINARY, name='assign')
# Add constraints
for i in Technicians:
    m.addConstr(gp.quicksum(Technician_job[i, j] for j in jobs) == 1, f"Assign_Technician_{i}")
for j in jobs:
    m.addConstr(gp.quicksum(Technician_job[i, j] for i in Technicians) == 1, f"Assign_job_{j}")

    # Set objective
m.setObjective(gp.quicksum(Technician_job[Technicians[i], jobs[j]] * cost_coeff[i][j]
                           for i in range(len(Technicians)) for j in range(len(jobs))), GRB.MINIMIZE)

# Solve
m.Params.OutputFlag = 0
m.optimize()
# Extract solution
if m.Status == GRB.OPTIMAL:
    Solution['production'] = {k: Technician_job[k].X for k in Technician_job}
    Solution['final_profit'] = m.ObjVal

  
    print("\nOptimal Result:")
    print("-" * 40)

    for (Technician, job), value in Solution['production'].items():
        if value > 0.5:   
            print(f"{Technician}  →  {job}")

    print("\nFinal Profit:", Solution['final_profit'])

else:
    print("No optimal solution found!")
