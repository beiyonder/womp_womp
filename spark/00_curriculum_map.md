# Apache Spark: From First Principles to Production
**Level**: Senior Data Engineer
**Philosophy**: No Magic, No Black Boxes.

## 🗺️ The Curriculum Map

This is not a reference manual. It is a structured narrative designed to build a consistent mental model of how Spark *actually* executes your code.

We progress through layers of abstraction:
1.  **The Physical Layer**: `01_core_architecture.md` - How bits move, where processes live, and how work is distributed.
2.  **The Logical Layer**: `02_spark_sql_internals.md` - How the Catalyst optimizer turns your high-level intent into efficient physical plans.
3.  **The Abstraction Layer**: `03_rdd_vs_dataframe.md` - The tradeoffs between control (RDD) and optimization (DataFrame/Dataset).
4.  **The Execution Layer**: `04_execution_strategies.md` - How data moves *between* nodes (Shuffles, Joins, Partitioning).
5.  **The Failure Layer**: `05_failure_modes_and_debugging.md` - When things break: OOMs, Skew, and Slow Stages.
6.  **The Pattern Layer**: `06_real_world_patterns.md` - Architecting for scale, cost, and reliability.

---

## 🧠 How to Use This Course (Pedagogy)

To truly master this material, you must move beyond passive reading.

### Rules of Engagement
1.  **Stop and Think**: When you see a 🛑 **STOP & RECALL** block, actually pause. Cover the screen. Try to explain the concept to an empty chair.
2.  **Mental Simulation**: Don't just memorize definitions. Visualize the data flowing. If I say "Shuffle", visualize buffers filling up, spilling to disk, and transferring over the network.
3.  **First Principles**: Always ask "Why?". Why is a shuffle expensive? (Because it involves disk I/O, network I/O, and serialization). Why does skew cause OOMs? (Because one task gets too much data).

---

## 🛠️ Prerequisites
- Basic familiarity with Python or Scala.
- Understanding of basic SQL (SELECT, GROUP BY, JOIN).
- A conceptual understanding that "distributed systems are hard".

Let's begin.
