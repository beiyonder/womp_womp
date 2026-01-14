# Module 1: Core Spark Architecture
**Concept**: The Physical Execution Model

## 1. The 10,000 Foot View: It's Just Processes

Forget "Spark" for a second. At its fundamental level, a Spark application is just a set of **Java Virtual Machines (JVMs)** communicating over a network.

There are only two kinds of processes you need to care about:
1.  **The Driver** (The Brain)
2.  **The Executors** (The Muscle)

```mermaid
graph TD
    subgraph Cluster
    D[Driver JVM] --"Task Definitions"--> E1[Executor 1 JVM]
    D --"Task Definitions"--> E2[Executor 2 JVM]
    D --"Task Definitions"--> E3[Executor 3 JVM]
    
    E1 --"Status Updates / Metrics"--> D
    E2 --"Status Updates / Metrics"--> D
    E3 --"Status Updates / Metrics"--> D
    end
```

### The Driver (The Brain)
- **Role**: It runs your `main()` function. It is where logic lives.
- **Responsibility**: 
    - It translates your user code (SQL/DataFrames) into a **DAG (Directed Acyclic Graph)**.
    - It schedules work (Tasks) onto Executors.
    - It tracks metadata (where are the files? where are the partitions?).
- **Failure**: If the Driver dies, the application dies. There is no recovery (unless using Kubernetes/Yarn restarts, but the volatile state is gone).

### The Executors (The Muscle)
- **Role**: They do the actual work.
- **Responsibility**:
    - They accept **Tasks** from the Driver.
    - They execute the code inside the task.
    - They report results (or failure) back to the Driver.
- **Lifecycle**: Executors can die and be replaced. Spark is fault-tolerant regarding executors.

---

## 2. Unpacking "Parallelism": Slots and Cores

A common misconception: "One Executor = One Thread". **False**.

An Executor is a JVM. Inside that JVM, there is a thread pool.
- **Spark Core (Slot)**: A thread available to run a task.
- **Parallelism**: The number of tasks that can run *simultaneously* across the entire cluster is `Total Executors * Cores per Executor`.

> **Mental Model**: Think of an Executor as an office building. The "Cores" are the desks. You can only put as many workers (Tasks) in the building as there are desks.

🛑 **STOP & RECALL**
1. If I have 10 Executors, and each has 4 Cores. How many tasks can run in parallel?
2. What technically *is* a Task? (Hint: It's a key unit of work sent to a thread).

---

## 3. The Life of a Job: Code to Execution

This is the most critical flow to understand.

1.  **User Code**: You write `df.filter(...).groupBy(...)`.
2.  **Logical Plan**: Spark understands *what* you want to do.
3.  **Physical Plan**: Spark decides *how* to do it (index scan? sort merge join?).
4.  **DAG Construction**: Spark breaks the plan into **Stages**.
    - **Stage**: A set of tasks that can be executed in parallel without shuffling data.
    - **Shuffle Boundary**: The wall between stages. Data *must* move around (repartition) before the next stage can begin.
5.  **Task Creation**: The Driver creates a Task for *each partition* of data in the stage.
6.  **Scheduling**: The Driver serializes the functionality (the code closure) and sends it to Executors.

### The Atomic Unit: The Partition
Spark parallelism is based on data, not just code.
- **1 Partition = 1 Task**.
- If you have 10 GB of data split into 100 partitions, Spark will spawn 100 tasks to process it.
- If you have 1000 cores but only 1 partition, 999 cores will sit idle. **Parallelism is bounded by partitions.**

---

## 4. Memory Model 101: The Unified Memory Manager

Inside the Executor JVM, memory is split into regions. This is "Unified Memory" (since Spark 1.6).

| Region | usage | Failure Mode |
| :--- | :--- | :--- |
| **Reserved Memory** | 300MB fixed for internal Spark internal recovery. | N/A |
| **User Memory** | (1 - spark.memory.fraction). For *your* generic objects, separate from Spark's accounting. | OOM if you create massive objects / UDFs. |
| **Spark Memory** | (spark.memory.fraction). Divided into Execution and Storage. | **Spilling** or OOM. |

**Spark Memory = Storage + Execution**
- **Storage**: Caching data (`.cache()`, `.persist()`) and broadcast variables.
- **Execution**: Shuffles, Joins, Sorts, Aggregations. Needs memory for buffers.

> **Dynamic Occupancy**: Execution memory can evict Storage memory if it needs space. Execution is king. You cannot evict Execution memory for Storage.

---

## 5. Active Recall & Checkpoint

Use the following questions to verify your mental model.

**Q1: Why does a "Shuffle" break a Stage?**
<details>
<summary>Click for Answer</summary>
Because a shuffle requires data reconfiguration. Task A in Stage 1 might need data that is currently on Node B. All parallel tasks must complete their "local" work (Writes) before the next set of tasks can begin reading the shuffled data. You cannot pipeline across a shuffle dependency.
</details>

**Q2: If I have a 100GB file and I load it into Spark with default settings, and my cluster has 1 core. What happens?**
<details>
<summary>Click for Answer</summary>
It will process, but extremely slowly. Spark will split the file into partitions (based on HDFS block size, usually 128MB). It will create ~800 tasks. Since you have 1 core, it will execute Task 1, then Task 2... sequentially. Parallelism = min(Cores, Partitions).
</details>

**Q3: Executing `df.filter(x > 10)` generates a task. What exactly is sent to the executor?**
<details>
<summary>Click for Answer</summary>
The Driver serializes the function `x > 10` (the closure) and sends this bytecode to the Executor. The Executor deserializes it and runs it against its local partition of data.
</details>
