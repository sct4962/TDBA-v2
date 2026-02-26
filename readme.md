# TDBA
**Transfer Data By Arduino**

***What is the goal ?*** Transfer data by only two Arduino connected together. That work with **Differential Signaling** and **Synchronus Transmission**.

- To send data (in bits), we use two wires as Differential Signaling, how does it work ? If **wire A** tension *>* **wire B** tension it is an **0** and **wire A** *<* **wire B** an **1**.

- To read data, we use two wires and with the Differential Signaling we read data, but to know the clock (delay of every bits) we use two wires and every delay define before by user when we read, we know the time of a bit.

So we need 6 wire to send and read data, to connect wire do like this:

- Arduino1 -> **9** to **7**

- Arduino1 -> **8** to **6**

- Arduino1 -> **10** to **11**

- Arduino2 -> **9** to **7**

- Arduino2 -> **8** to **6**

- Arduino2 -> **10** to **11**

Now in every Arduino upload ***TDBA.ino*** with *Arduino IDE*.

To run the program launch two times ***main.py*** and select the good COM port.

Now try it.