# Super-Critical Vacuum-Laser Interaction — Schwinger Limit Simulation

This component implements the algorithmic definition and numerical modeling of macro-particle interactions within a pure, unattenuated super-critical vacuum-laser focus. It provides numerical evidence of extreme quantum radiation reactions and cascade initiation conditions exactly at the Schwinger barrier.

## 📊 Visual Output

The script renders a comprehensive layout composed of dos analytical views:
* **Quantum Radiation Reaction Dynamics:** An advanced tracking plot displaying the relativistic energy (\(\gamma\)) of an injected electron. It documents the severe, discrete energy drops (Quantum Collapses) that occur when the particle triggers massive photonic conversions.
* **Evolution of \(\chi_e\) over the Schwinger Barrier:** A timeline showing the invariant parameter scaling past the critical threshold. It includes a red dashed mathematical barrier at \(\chi_e = 1\) to demonstrate threshold saturation under pure vacuum conditions.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Direct simulation of an unattenuated instantaneous field reaching \(E_{\text{Schwinger}} = 1.32 \times 10^{18}\) V/m, utilizing an enhanced transition probability function \(P = 0.28 \cdot (1 - e^{-\chi_e^2})\) that drives the system toward cascade saturation.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Executed over an extended 1200-step temporal matrix at a fixed attosecond scale to resolve asymptotic behavior at the peak focus.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```
2. Run the computational script:
   ```bash
   python super_critical_vacuum_laser_interaction.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
