# 🤖 Baymax Care Companion — Repair Challenge

<p align="center">
  <img src="/media/baymax.jpeg" width="240" alt="">
</p>

<p align="center">
  <b>"Hello. I am Baymax, your personal healthcare companion."</b>
</p>

---

## System Notice

Baymax was designed to monitor vital signs, process sensor data, and provide appropriate care assessments.

He performed his duties reliably.

Until now.

Baymax is no longer behaving as expected.

Something in his system has changed.

His care capability has been compromised.

---

## Your Mission

Restore Baymax.

You are provided with his system exactly as it exists now.

Clone the repository.  
Build the project.  
Run Baymax.  
Observe his behavior.  
Determine what is wrong.  
Fix it.

Return Baymax to full operational status.

---

## Environment

Baymax operates entirely inside a containerized ROS 2 environment.

All required dependencies are included within the system.

---

## Startup Procedure

From the repository root:

Build Baymax:

```bash
docker compose build
````

Initialize Baymax:

```bash
docker compose up -d
```

Enter Baymax system:

```bash
docker compose exec baymax bash
```

Activate Baymax:

```bash
ros2 launch baymax_care_companion baymax_pipeline.launch.py
```

---

## Deliverable

Provide a corrected version of Baymax's system with full functionality restored.

---

## Status Report

```
Baymax Care Companion v1.0

System state: DEGRADED
Diagnostic state: UNKNOWN
Care capability: COMPROMISED

Assistance required.
```

---

<p align="center">
  <b>Baymax is waiting.</b>
</p>

