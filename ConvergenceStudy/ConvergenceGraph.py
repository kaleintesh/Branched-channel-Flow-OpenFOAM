import matplotlib.pyplot as plt
cells = []
pressure = []

for case in range(1, 8):
    block_mesh_dict_path = f'YJunction{case}/log.blockMesh'
    surface_field_value_path = f'YJunction{case}/postProcessing/inletPressure/0/surfaceFieldValue.dat'
    with open(block_mesh_dict_path, 'r') as file:
        for line in file:
            if 'nCells' in line:
                cells.append(int(line.split()[-1]))
                break
    with open(surface_field_value_path, 'r') as file:
        lines = file.readlines()
        last_line = lines[-1].strip()
        pressure.append(float(last_line.split()[-1]))

print("Cell counts:", cells)
print("Pressure values:", pressure)
plt.figure(figsize=(8, 5))
plt.plot(cells, pressure, marker='o', linestyle='-', color='b')
plt.xlabel('Number of Cells')
plt.ylabel('Area-Averaged Inlet Pressure [Pa]')
plt.title('Mesh Independence Study (Re = 90)')
plt.xticks(cells)
plt.grid(True, which="both", ls="-", alpha=0.5)
plt.savefig('mesh_convergence.png', dpi=300, bbox_inches='tight')
plt.show()
print("\n=== Convergence Analysis ===")
if len(pressure) >= 3:
    final_pressure = pressure[-1]
    prev_pressure = pressure[-2]
    rel_diff = abs((final_pressure - prev_pressure) / final_pressure * 100)
    print(f"Final pressure: {final_pressure:.6f} Pa")
    print(f"Previous pressure: {prev_pressure:.6f} Pa")
    print(f"Relative difference: {rel_diff:.3f}%")
    tolerance = 1.0
    if rel_diff < tolerance:
        print(f"✓ CONVERGED (difference < {tolerance}%)")
    else:
        print(f"✗ Not yet converged (difference > {tolerance}%)")
