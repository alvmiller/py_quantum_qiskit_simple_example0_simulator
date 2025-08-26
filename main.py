# quantum 
# quantum programming how to start basics for beginners
# quantum program simple example
# https://www.youtube.com/watch?v=JOJ5zihcd6Q
# https://www.youtube.com/watch?v=WifWdbXjG00
# https://medium.com/@charlie.thomas_94667/basic-quantum-computing-introduction-f83dcfbd0e40
# https://www.spinquanta.com/news-detail/learn-quantum-computing-proven-ways-for-beginners20250120032606
# https://dzone.com/articles/how-to-program-a-quantum-computer-a-beginners-guide
# https://dev.to/taradev/a-beginners-guide-to-starting-your-journey-in-quantum-computing-300o
# https://learn.microsoft.com/en-us/azure/quantum/qsharp-overview
# https://www.dwavequantum.com/learn/training/
# https://quantumzeitgeist.com/the-2-minute-guide-to-quantum-programming/
# https://uptaught.com/beginners-guide-how-to-start-learning-quantum-computing-no-phd-required/
# https://akava.io/blog/demystifying-quantum-computing-a-beginners-guide-for-developers
# https://mayursurani.medium.com/demystifying-quantum-coding-a-beginners-guide-to-quantum-computing-4996fb3eec92
# https://www.nqcc.ac.uk/a-guide-to-online-resources-for-learning-quantum-computing/
# https://towardsdatascience.com/quantum-computing-for-complete-beginners-63b989ded053/
# https://quantum.cloud.ibm.com/learning/en
# https://quantum.cloud.ibm.com/docs/en/tutorials/hello-world
# https://enccs.se/tutorials/2024/02/quantum-computing-for-beginners-part-1/
# https://www.quantum-inspire.com/kbase/code-examples/
# https://www.bluequbit.io/quantum-programming-languages
# https://github.com/primaryobjects/quantum
# https://learn.microsoft.com/en-us/azure/quantum/tutorial-qdk-explore-entanglement?pivots=ide-azure-copilot
# https://docs.dwavequantum.com/en/latest/quantum_research/index_examples_beginner.html
# https://www.kaggle.com/code/ashishpatel26/quantum-computing-introduction-using-python
# https://medium.com/@restudad/integrating-python-with-quantum-computing-a-practical-guide-dcd88bb01f81
# https://www.geeksforgeeks.org/python/build-a-simple-quantum-circuit-using-ibm-qiskit-in-python/
# https://github.com/quantumlib/Cirq
# https://github.com/artiste-qb-net/qubiter
# https://code.google.com/archive/p/pyqu/
# https://www.ibm.com/quantum/qiskit
# https://habr.com/ru/articles/902472/
# https://habr.com/ru/companies/yandex/articles/510054/
# https://github.com/primaryobjects/quantum/blob/master/hello.py
# https://github.com/primaryobjects/quantum/blob/master/superposition.py
# https://github.com/primaryobjects/quantum/blob/master/basic.py
# https://stackoverflow.com/questions/78027912/unable-to-import-execute-function-from-qiskit-library
# https://quantum.cloud.ibm.com/docs/en/migration-guides/qiskit-1.0-features
# https://github.com/Qiskit/qiskit/issues/11846
# https://quantumcomputing.stackexchange.com/questions/40092/problem-with-importing-some-packages-in-qiskit

# pip install qiskit
# pip install qiskit-aer
# python main.py

import qiskit
from qiskit import transpile
from qiskit_aer import AerSimulator

# Setup a qubit.
qr = qiskit.QuantumRegister(1)
cr = qiskit.ClassicalRegister(1)
circuit = qiskit.circuit.QuantumCircuit(qr, cr)
backend = AerSimulator()

# Measure the value of the qubit.
circuit.measure(qr, cr);

# Execute the program in the simulator.
print("Running on the simulator.")
new_circuit = transpile(circuit, backend)
job = backend.run(new_circuit)
print("Job result: " + str(job.result().get_counts()))
