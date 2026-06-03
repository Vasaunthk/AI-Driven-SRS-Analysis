# AI-Driven SRS Change Analysis System

## Overview
This repository contains the implementation of a state-of-the-art AI-driven system designed to analyze and detect differences between Software Requirement Specification (SRS) documents. By automating the comparison process, this system mitigates risks associated with requirement changes in large-scale software engineering projects.

## System Architecture
- **Backend**: Robust API built with `FastAPI` for processing file uploads, executing document comparison logic, and serving risk analysis metrics.
- **Frontend**: An intuitive Web UI designed for seamless user interaction, enabling easy file uploads and presenting detailed dashboard reports.
- **Models**: Leverages advanced Machine Learning algorithms, including Natural Language Processing (NLP) and TF-IDF scoring, to accurately map and compare contextual differences in SRS files.

## Project Highlights
- **Automated Risk Analysis**: Instantly highlights critical changes between document versions.
- **Scalable Architecture**: Decoupled frontend and backend for scalable deployments.
- **High Accuracy**: Utilizes NLP to understand context rather than just textual diffs.
