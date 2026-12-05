# Student Management System — DevOps Assignment 2

A beginner-friendly Flask + SQLite CRUD application with GitHub Actions, Docker, Terraform and Ansible.

## Requirements

- Python 3.12+
- Git
- Docker Desktop (Windows/Mac) or Docker Engine + Compose plugin (Linux)
- Terraform 1.5+
- Ansible (recommended: Ubuntu/WSL or Linux)

## 1. Run locally first

Create and activate a virtual environment:

**Windows PowerShell**
```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install and run:
```bash
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## 2. Run automated tests

```bash
pytest -v
```

The tests cover page loading, adding, updating, deleting and the health endpoint.

## 3. Git and GitHub

Create an empty GitHub repository named `devops-student-management`, then:

```bash
git init
git branch -M main
git add .
git commit -m "Initial commit: create Flask student application"
git remote add origin https://github.com/YOUR-USERNAME/devops-student-management.git
git push -u origin main

git switch -c development
git add README.md
git commit -m "Add project setup documentation"
git push -u origin development

git switch -c feature/student-validation
```

Make a small meaningful improvement (for example, update the page heading or add validation), then:
```bash
git add .
git commit -m "Add student input validation"
git push -u origin feature/student-validation
git switch development
git merge feature/student-validation
git push origin development
```
Replace YOUR-USERNAME with your actual GitHub username. Do not use someone else's repository.

## 4. GitHub Actions CI

The workflow is already in `.github/workflows/ci.yml`. Push the repository to GitHub and open its **Actions** tab. It checks out the code, installs Python dependencies, runs pytest and builds a Docker image.

## 5. Docker image

Start Docker Desktop / Docker Engine, then from the project root:
```bash
docker build -t student-management-system:1.0 .
docker run --rm -p 5000:5000 student-management-system:1.0
```
Open http://localhost:5000. Stop the foreground container with Ctrl+C.

## 6. Terraform — provision local Docker infrastructure

Make sure Docker is running. From the project root:
```bash
cd terraform
terraform init
terraform validate
terraform plan
terraform apply
```
Type `yes` when Terraform asks for confirmation. Then:
```bash
terraform output
```
Return to the project root before the next section:
```bash
cd ..
```

Terraform creates two resources: a Docker network and a Docker volume. These are used by Compose.

## 7. Ansible — configure the environment

Run this from the project root in Linux/WSL with Ansible installed:
```bash
ansible --version
ansible-playbook -i ansible/inventory.ini ansible/playbook.yml
```
Run it a second time:
```bash
ansible-playbook -i ansible/inventory.ini ansible/playbook.yml
```
The second run should report `changed=0` if the files have not changed. This demonstrates idempotency.

## 8. Deploy with Docker Compose

From the project root, after Terraform and Ansible:
```bash
docker compose config
docker compose up --build -d
docker compose ps
```
Open http://localhost:5000 and verify add, view, update and delete.

View logs:
```bash
docker compose logs -f
```
Stop with:
```bash
docker compose down
```
The named Docker volume preserves the database when the container is recreated. Do not use `docker compose down -v` unless you intend to delete stored data.

## 9. Demonstrate an application update

Make a visible change in `templates/index.html`, such as changing the heading. Then:
```bash
git add .
git commit -m "Update application heading"
git push
docker compose up --build -d
```
Refresh the browser and capture the updated application.

## 10. Terraform destroy

First stop Compose:
```bash
docker compose down
```
Then:
```bash
cd terraform
terraform destroy
```
Type `yes` to confirm. This deletes the Docker network and volume created by Terraform, including the persisted student database in that volume.

## Submission checklist

- GitHub repository URL; main and development branches; feature branch merge; at least three meaningful commits.
- `.github/workflows/ci.yml` and successful Actions run screenshot.
- `tests/test_app.py` and successful pytest output screenshot.
- `Dockerfile`, `compose.yaml`, Docker image/container screenshots.
- `terraform/` files and screenshots for init, validate, plan, apply, output and destroy.
- `ansible/inventory.ini`, `ansible/playbook.yml`, first and second execution outputs.
- Running application screenshots showing add, view, update and delete.
- Updated application screenshot after redeployment.

## Notes

- Run Terraform `apply` before Docker Compose because Compose expects the network and volume to exist.
- Ansible is easiest to run in Ubuntu/WSL or Linux. Docker Desktop can provide the Docker Engine used by Terraform and Compose.
- Do not submit screenshots alone: submit all editable source/configuration files as required by the assignment.
- Never commit passwords or real secrets to GitHub.


Prepare By Usama Bin Tariq for DevOps BSE 7B BUKC