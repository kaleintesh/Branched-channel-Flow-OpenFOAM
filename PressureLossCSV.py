import csv

Re = [30, 60, 90]
D=0.2
nu=1.59e-5
Uin, pin = [], []

for R in Re:
    path = f'YJunction{R}/postProcessing/inletPressure/0/surfaceFieldValue.dat'
    with open(path, 'r') as file:
        lines = file.readlines()
        pin.append(float(lines[-1].split()[-1]))
    Uin.append(float(R*nu/D))

dP = [None] * len(Re)
K = [None] * len(Re)
rho = 1.165
dP = [p * rho for p in pin]
K = [(2*pin[i]/(Uin[i]*Uin[i])) for i in range(3)]

table_data = []
for i in range(len(Re)):
    table_data.append([Re[i],Uin[i],pin[i],dP[i],K[i]])

csv_file_path = 'PressureLoss.csv'

with open(csv_file_path, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Re", "Inlet U", "kin p inlet","Physical dP","K-factor"])
    writer.writerows(table_data)
