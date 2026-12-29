\# CloudOps – Self-Service Cloud Deployment \& Automation Platform



!\[Python](https://img.shields.io/badge/Python-3776AB?logo=python\&logoColor=white) !\[Django](https://img.shields.io/badge/Django-092E20?logo=django\&logoColor=white) !\[Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker\&logoColor=white) !\[AWS](https://img.shields.io/badge/AWS-232F3E) !\[Jenkins](https://img.shields.io/badge/Jenkins-D24939?logo=jenkins\&logoColor=white) !\[Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?logo=kubernetes\&logoColor=white) !\[Terraform](https://img.shields.io/badge/Terraform-844FBA?logo=terraform\&logoColor=white) !\[Ansible](https://img.shields.io/badge/Ansible-EE0000?logo=ansible\&logoColor=white) !\[Helm](https://img.shields.io/badge/Helm-0F1689?logo=helm\&logoColor=white) !\[MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql\&logoColor=white) !\[Prometheus](https://img.shields.io/badge/Prometheus-E6522C?logo=prometheus\&logoColor=white) !\[Grafana](https://img.shields.io/badge/Grafana-F46800?logo=grafana\&logoColor=white) !\[Maven](https://img.shields.io/badge/Maven-C71A36?logo=apachemaven\&logoColor=white)



\*\*An end-to-end DevOps learning and portfolio project by Anjal K.\*\*



\## Table of contents



\- \[Introduction](#1-introduction)

\- \[Architecture](#2-architecture)

\- \[Technology stack](#3-technology-stack)

\- \[Application](#4-application)

\- \[Local setup](#5-local-setup)

\- \[Git and GitHub](#6-git-and-github)

\- \[Docker](#7-docker)

\- \[AWS EC2](#8-aws-ec2)

\- \[Jenkins CI/CD](#9-jenkins-cicd)

\- \[Terraform](#10-terraform)

\- \[Ansible](#11-ansible)

\- \[Kubernetes](#12-kubernetes)

\- \[Helm](#13-helm)

\- \[Maven](#14-maven)

\- \[Monitoring](#15-monitoring)

\- \[Security](#16-security)

\- \[Testing](#17-testing)

\- \[Troubleshooting](#18-troubleshooting)

\- \[Repository structure](#19-repository-structure)

\- \[Screenshots](#20-screenshots)

\- \[Limitations and roadmap](#21-limitations-and-roadmap)

\- \[Learning outcomes](#22-learning-outcomes)



\## 1. Introduction



CloudOps is a Django and MySQL web application supported by an automated software delivery workflow. It allows authenticated users to manage software projects and maintain deployment records, while Jenkins automates the delivery of CloudOps itself to AWS EC2.



\### What problem does it solve?



In a traditional manual deployment, a developer copies source code to a server, installs dependencies, configures the database, runs migrations and starts the application. Repeating these steps manually can introduce configuration differences, mistakes and downtime.



CloudOps demonstrates how DevOps tools can make this process repeatable, observable and easier to troubleshoot. A source-code change can trigger an automated build, image publication, deployment and health check.



\### What is DevOps?



DevOps combines development and operations practices to improve collaboration and software delivery. CI (continuous integration) integrates and validates code changes frequently. CD (continuous delivery/deployment) automates the preparation or release of validated changes to an environment.



\### Scope of this project



| Environment | Purpose |

|---|---|

| AWS EC2 | Main application deployment, Jenkins and infrastructure monitoring |

| Local Minikube | Kubernetes and Helm orchestration practice |

| AWS Terraform lab | Separate VPC and network provisioning exercise |

| Maven module | Separate Java build and testing pipeline |



The dashboard tracks deployment records. Creating a record does not automatically create AWS resources or trigger Jenkins. The automation pipeline deploys CloudOps itself. This distinction is important when evaluating the project.



\## 2. Architecture



```mermaid

flowchart TD

&#x20;   DEV\[Developer] -->|Git push| GH\[GitHub]

&#x20;   GH -->|SCM polling and checkout| J

&#x20;   subgraph AWS\[AWS EC2 - Ubuntu]

&#x20;       J\[Jenkins] --> B\[Docker build and syntax validation]

&#x20;       B -->|Local versioned image| C\[Docker Compose deployment]

&#x20;       J -->|Migrations and health check| C

&#x20;       C --> WEB\[Django container]

&#x20;       WEB -->|MySQL protocol 3306| DB\[MySQL container]

&#x20;       DB --> VOL\[(Persistent Docker volume)]

&#x20;       NE\[Node Exporter] -->|Host metrics| PR\[Prometheus]

&#x20;       PR --> GR\[Grafana]

&#x20;   end

&#x20;   B -->|Publish image| DH\[Docker Hub]

&#x20;   USER\[Authorized user] -->|SSH tunnel| WEB

&#x20;   AN\[Ansible] -->|SSH configuration| AWS

&#x20;   subgraph K8S\[Local Minikube lab]

&#x20;       HELM\[Helm or raw manifests] --> SVC\[ClusterIP Service]

&#x20;       SVC --> POD\[Django Pods]

&#x20;       POD --> MYSQL\[MySQL StatefulSet]

&#x20;       MYSQL --> PVC\[(Persistent Volume Claim)]

&#x20;   end

&#x20;   DH -.->|Published image option| POD

&#x20;   TF\[Terraform] --> VPC\[Separate AWS VPC lab]

&#x20;   VPC --> PUB\[Public subnet and route]

&#x20;   VPC --> PRIV\[Private subnet and route]

```



\### How a code change reaches the server



1\. The developer modifies code locally and commits it using Git.

2\. The commit is pushed to GitHub's main branch.

3\. Jenkins detects changes through SCM polling and checks out the repository.

4\. Docker builds a new image containing the application and its dependencies.

5\. Jenkins validates Python syntax and publishes the image to Docker Hub with a build-number tag and a latest tag.

6\. Jenkins ensures MySQL is healthy and runs Django database migrations.

7\. Docker Compose updates the web container using the newly built local image on EC2. The database volume is retained.

8\. Jenkins checks Django configuration and requests the login endpoint until it receives HTTP 200 or reaches its retry limit.

9\. An authorized user accesses the application through an SSH tunnel. Prometheus and Grafana provide host-level monitoring.



The Kubernetes lab is deployed separately; Jenkins does not automatically deploy to Minikube. Terraform does not manage the existing EC2 application server.



\## 3. Technology stack



| Technology | Beginner-friendly meaning | Role in CloudOps |

|---|---|---|

| Python | Programming language | Application logic |

| Django | Python web framework | Authentication, views, models and dashboard |

| Django REST Framework | Toolkit for HTTP APIs | Project and deployment APIs |

| MySQL | Relational database | Persistent user, project and deployment records |

| Linux | Operating system | EC2 server environment |

| Git | Version control | Track code changes |

| GitHub | Remote Git hosting | Store and share source code |

| Docker | Container packaging and runtime | Build and run application images |

| Docker Compose | Multi-container configuration tool | Manage web, database and monitoring services |

| Docker Hub | Container image registry | Publish versioned images |

| AWS EC2 | Cloud virtual machine | Host application and automation tools |

| Jenkins | Automation server | Build, validate and deploy code |

| Terraform | Infrastructure as Code tool | Provision AWS network resources |

| Ansible | Configuration automation tool | Configure and verify the server |

| Kubernetes | Container orchestrator | Manage replicas, networking and recovery |

| Helm | Kubernetes package manager | Template and manage releases |

| Maven | Java build tool | Separate Java CI demonstration |

| Prometheus | Metrics collection system | Scrape and store infrastructure metrics |

| Node Exporter | Linux metrics exporter | Expose CPU, memory, disk and network metrics |

| Grafana | Visualization platform | Display monitoring dashboards |

| WhiteNoise | Django static-file middleware | Serve collected CSS and other static assets |



\## 4. Application



Django follows a model-template-view approach. Models describe stored data, views process requests, and templates generate HTML. MySQL stores the records independently of the application process.



\### Main modules



| Module | Responsibility |

|---|---|

| accounts | Registration, authentication and dashboard |

| projects | User-specific project management |

| deployments | Deployment records, versions, status and history |

| config | Django settings and root URL configuration |

| templates | User interface |



\### Data relationships



```mermaid

&#x20;erDiagram

&#x20;   USER ||--o{ PROJECT : owns

&#x20;   PROJECT ||--o{ DEPLOYMENT : contains

&#x20;   PROJECT {

&#x20;       string name

&#x20;       string description

&#x20;       string repository\_url

&#x20;       datetime created\_at

&#x20;   }

&#x20;   DEPLOYMENT {

&#x20;       string version

&#x20;       string status

&#x20;       string deployment\_log

&#x20;       datetime created\_at

&#x20;   }

```



A user can own multiple projects. A project can contain multiple deployment records. Deployment statuses represent tracked information such as pending, running, success or failed; they are not proof of an independently executed infrastructure operation.



\### Main endpoints



| Path | Purpose |

|---|---|

| `/accounts/login/` | Authentication |

| `/accounts/dashboard/` | Dashboard |

| `/deployments/` | Deployment history |

| `/deployments/create/` | Create a deployment record |

| `/api/projects/` | Projects API |

| `/api/deployments/` | Deployments API |

| `/admin/` | Django administration |



\## 5. Local setup



These instructions target Windows CMD for the Python application. Linux commands in later sections are explicitly identified. Docker Desktop is needed for container exercises, not for native Django development.



\### Prerequisites



Install Git, Python 3.13, MySQL 8.4 and a code editor. For container exercises install Docker Desktop with Linux containers. For the additional labs install the corresponding CLI tools: AWS CLI, Terraform, Ansible (Linux/WSL), kubectl, Minikube, Helm, Java and Maven.



\### Clone and prepare Python



```cmd

git clone https://github.com/anjalk591-in/CloudLaunch.git

cd CloudLaunch

python -m venv venv

venv\\Scripts\\activate

python -m pip install -r requirements.txt

```



A virtual environment isolates Python dependencies from other projects. On Linux use `source venv/bin/activate` instead.



\### Prepare MySQL



Open MySQL as an administrator, for example with `mysql -u root -p`. For a new local database only, execute the following SQL, replacing the example password with a unique strong password. If the database or user already exists, inspect the existing configuration rather than recreating or deleting it.



```sql

CREATE DATABASE cloudops\_db CHARACTER SET utf8mb4;

CREATE USER 'cloudops\_user'@'localhost' IDENTIFIED BY 'REPLACE\_WITH\_STRONG\_PASSWORD';

GRANT ALL PRIVILEGES ON cloudops\_db.\* TO 'cloudops\_user'@'localhost';

```



The application uses a dedicated database account rather than the MySQL root account. The privileges are scoped to the application database, including schema migrations.



\### Configure environment variables



Generate a secret key locally:



```cmd

python -c "from secrets import token\_hex; print(token\_hex(32))"

```



Create `.env` beside `manage.py` and replace the placeholders privately:



```dotenv

DB\_NAME=cloudops\_db

DB\_USER=cloudops\_user

DB\_PASSWORD=REPLACE\_WITH\_DATABASE\_PASSWORD

DB\_HOST=127.0.0.1

DB\_PORT=3306

DJANGO\_SECRET\_KEY=REPLACE\_WITH\_GENERATED\_KEY

DJANGO\_DEBUG=True

DJANGO\_ALLOWED\_HOSTS=localhost,127.0.0.1

DJANGO\_HTTPS\_ENABLED=False

```



| Variable | Meaning |

|---|---|

| DB\_NAME | Database name |

| DB\_USER / DB\_PASSWORD | Application database credentials |

| DB\_HOST / DB\_PORT | Database network address |

| DJANGO\_SECRET\_KEY | Key used for Django cryptographic signing |

| DJANGO\_DEBUG | Detailed development errors; false on EC2 |

| DJANGO\_ALLOWED\_HOSTS | Accepted HTTP hostnames |

| DJANGO\_HTTPS\_ENABLED | Enables HTTPS-dependent security settings |



Do not commit `.env`. Check with `git check-ignore .env` and `git ls-files -- .env` (the second command should return nothing).



\### Start the application



```cmd

python manage.py check

python manage.py migrate

python manage.py collectstatic --noinput

python manage.py createsuperuser

python manage.py runserver

```



Migrations create or update database tables. `collectstatic` gathers static assets into a single directory. `createsuperuser` is optional for admin access. Open http://127.0.0.1:8000 and register or sign in. Stop the development server using Ctrl+C.



\## 6. Git and GitHub



Git records source changes; GitHub provides a remote repository. Jenkins checks the remote main branch for new commits.



```cmd

git status

git diff

git add README.md

git commit -m "Update project documentation"

git push origin main

```



Stage only intended files. Never force-push to solve an ordinary synchronization problem. Keep credentials, virtual environments, Terraform state and generated files out of Git.



Repository: https://github.com/anjalk591-in/CloudLaunch



\## 7. Docker



\### Concepts



An image is a packaged application and its dependencies. A container is a running instance of that image. A Dockerfile describes how to build the image. A volume persists data beyond a container's lifecycle. Compose defines multiple cooperating containers in YAML.



\### Implementation



The Dockerfile uses a Python 3.13 slim base, installs MySQL client build dependencies, installs Python requirements, copies source code and collects static files. A temporary build-time key allows static collection without embedding the runtime secret. The container listens on port 8000 using Django's development server for this demonstration.



The web container connects to MySQL over a Docker network. On EC2 the database hostname is `db`, the Compose service name, not localhost. MySQL uses a persistent volume and is not published to the public internet.



```mermaid

flowchart LR

&#x20;   U\[SSH tunnel] -->|127.0.0.1:8000| W\[Django container]

&#x20;   W -->|db:3306| D\[MySQL container]

&#x20;   D --> V\[(mysql\_data)]

```



\### Build and inspect locally



```cmd

docker version

docker build -t cloudops:secure-v1 .

docker image ls

docker run --rm --entrypoint ls cloudops:secure-v1 /app/staticfiles

```



To start the local Compose stack, first inspect `docker-compose.yml` and ensure the web service receives `DJANGO\_SECRET\_KEY`, the database credentials and the correct container database hostname. If Compose initializes MySQL, provide a unique `MYSQL\_ROOT\_PASSWORD` in the ignored environment file as well. Do not assume an older Compose file already contains the new security variables.



```cmd

docker compose up -d --build

docker compose ps

docker compose exec web python manage.py migrate

docker compose exec web python manage.py check

docker compose logs --tail=50 web

```



Use the host port configured in Compose. `docker compose down` stops the stack; adding `-v` deletes its named volumes and may destroy the database. Avoid it unless intentionally resetting disposable data.



Docker Hub: https://hub.docker.com/r/anjal591/cloudops



\## 8. AWS EC2



EC2 is a virtual server in AWS. A VPC is an isolated network; subnets divide it into address ranges. A route table determines where network traffic goes. An Internet Gateway enables internet routing for suitably configured public resources. Security Groups act as stateful virtual firewalls. IAM roles provide temporary AWS credentials without embedding access keys on the server.



\### Implemented deployment



The Ubuntu EC2 instance runs Docker, Jenkins, the CloudOps web/database stack and the monitoring stack. Administrative services bind to loopback addresses, and SSH access is restricted. The EC2 instance uses an IAM role and IMDSv2.



\### Access from Windows CMD



Use the current EC2 public address and your own private key path. Replace the placeholders; never upload the PEM file to GitHub.



```cmd

ssh -i "PATH\_TO\_KEY.pem" ubuntu@EC2\_PUBLIC\_IP

```



After login, run on Ubuntu:



```bash

cd \~/cloudops-deployment

docker compose ps

docker compose exec -T web python manage.py check

curl -I http://127.0.0.1:8000/accounts/login/

```



The EC2 deployment directory is separate from the Git checkout and contains its own Compose file and protected `.env`. The web image is selected using `IMAGE\_TAG`; Jenkins supplies the build number. The database service uses MySQL 8.4 and a persistent volume.



\### SSH tunneling



Open a separate \*\*Windows CMD\*\* window, not the Ubuntu shell:



```cmd

ssh -i "PATH\_TO\_KEY.pem" -N -L 8001:127.0.0.1:8000 -L 8080:127.0.0.1:8080 -L 3000:127.0.0.1:3000 -L 9090:127.0.0.1:9090 ubuntu@EC2\_PUBLIC\_IP

```



Keep the terminal open. `-N` prevents opening a remote shell and `-L` forwards a local port through the encrypted SSH connection. If a port is already in use, close the duplicate tunnel or choose another local port.



| Service | Local browser address | EC2 port |

|---|---|---|

| CloudOps | http://localhost:8001 | 8000 |

| Jenkins | http://localhost:8080 | 8080 |

| Grafana | http://localhost:3000 | 3000 |

| Prometheus | http://localhost:9090 | 9090 |



AWS resources can incur charges. Review billing and remove unused lab resources deliberately; preserve data and backups before deleting persistent infrastructure.



\## 9. Jenkins CI/CD



Jenkins is an automation server. A pipeline is a sequence of stages defined in a Jenkinsfile. A build is one execution of the pipeline. Credentials stored in Jenkins can be injected into a build without hardcoding them in source code.



\### Job configuration



The application job uses Pipeline script from SCM, GitHub repository CloudLaunch, branch `\*/main`, script path `Jenkinsfile` and SCM polling `H/2 \* \* \* \*`. The polling schedule checks periodically for changes rather than using a webhook.



| Stage | What happens | Why it matters |

|---|---|---|

| Checkout Source Code | Fetch the selected commit | Build the intended source version |

| Verify Environment | Check Git, Docker and Compose | Detect missing tools early |

| Build Docker Image | Build and tag by build number and latest | Produce a traceable deployable artifact |

| Validate Application | Run Python compileall | Detect syntax errors; not a full test suite |

| Push to Docker Hub | Authenticate with stored credentials and publish | Distribute versioned artifacts |

| Deploy Application | Wait for DB, migrate and update web | Automate deployment |

| Verify Deployment | Run Django check and HTTP health retries | Detect basic runtime failures |



```mermaid

flowchart TD

&#x20;   A\[Checkout] --> B\[Verify tools] --> C\[Build image] --> D\[Syntax validation] --> E\[Publish image] --> F\[Wait for DB and migrate] --> G\[Update web container] --> H{Login endpoint HTTP 200?}

&#x20;   H -->|Yes| I\[Successful build]

&#x20;   H -->|No after retries| J\[Failed build and logs]

```



\### Credentials and image versions



GitHub and Docker Hub credentials are managed by Jenkins. Docker Hub authentication uses a temporary Docker configuration and password-stdin. Image tags such as `12` identify builds; `latest` is a mutable convenience tag. The deployment uses the build-number tag and the local image on the same EC2 host. Concurrent builds are disabled.



\### Verification



Inspect the Jenkins Console Output, then run on EC2:



```bash

cd \~/cloudops-deployment

docker compose ps

docker inspect cloudops-web --format '{{.Config.Image}}'

docker compose exec -T web python manage.py check

```



A green Jenkins build confirms the configured pipeline stages passed, not that every application feature or security requirement has been tested. Automatic rollback is not implemented. Rolling back application code may also require a database migration compatibility review.



\## 10. Terraform



Terraform defines infrastructure in configuration files rather than relying on manual console clicks. A provider communicates with a platform such as AWS. Resources describe infrastructure, variables supply inputs, outputs expose useful values, and state tracks managed objects.



\### Implemented AWS networking lab



| Resource | Configuration |

|---|---|

| Region | ap-south-2 |

| VPC | 10.0.0.0/16 |

| Public subnet | 10.0.1.0/24 |

| Private subnet | 10.0.2.0/24 |

| Internet Gateway | Attached to lab VPC |

| Route tables | Separate public and private tables |

| Security Group | No inbound rules in the lab configuration |



The public route table includes an internet route; the private subnet does not have a NAT Gateway in this lab. No application EC2 instance is provisioned by this configuration.



From the repository's Terraform directory, with an authorized non-root AWS identity:



```bash

aws sts get-caller-identity

terraform init

terraform fmt -check

terraform validate

terraform plan

```



Review the plan before running `terraform apply`. Use `terraform output` to inspect configured outputs. For cleanup, review `terraform plan -destroy` before intentionally running `terraform destroy` against the correct lab state. State and private variable files must not be committed. The dependency lockfile should be versioned.



\## 11. Ansible



Ansible automates server configuration through SSH. An inventory lists managed hosts, a playbook describes tasks, and modules perform operations. Idempotency means repeated execution should converge to the same desired state without unnecessary changes.



The project playbook installs essential Linux utilities, verifies Docker and Jenkins, creates `/opt/cloudops`, generates server information and inspects containers. It assumes Docker and Jenkins already exist; it is not a complete bootstrap installer.



\### Run from Linux or WSL



```bash

cd ansible

cp inventory.ini.example inventory.ini

```



Edit the ignored inventory to use the current EC2 address, SSH username and Linux-accessible private key path. Keep the key outside the repository with restricted permissions. Inspect the directory with `ls` to identify the actual playbook filename.



```bash

ansible -i inventory.ini all -m ping

ansible-playbook -i inventory.ini YOUR\_PLAYBOOK\_FILENAME.yml --syntax-check

ansible-playbook -i inventory.ini YOUR\_PLAYBOOK\_FILENAME.yml

```



Replace the playbook filename placeholder before executing. The original exercise produced 12 successful tasks, four changes on the first run and zero changes on the second run, with no failures. This demonstrates repeatability for the tested configuration.



\## 12. Kubernetes



Kubernetes manages containerized applications using declarative objects. A cluster contains nodes; a Pod is the smallest deployable unit. A Deployment manages interchangeable application replicas, while a StatefulSet gives stateful workloads stable identities and storage associations.



\### Implemented objects



| Object | Role |

|---|---|

| Namespace | Isolate CloudOps resources |

| Deployment | Manage Django replicas |

| Service | Provide stable internal networking |

| ConfigMap | Supply non-secret database settings |

| Secret | Supply credentials and signing key |

| StatefulSet | Manage MySQL |

| PVC | Request persistent database storage |

| Readiness probe | Decide whether a Pod should receive traffic |

| Liveness probe | Detect a container requiring restart |

| Resource requests/limits | Define scheduling needs and usage boundaries |



```mermaid

flowchart LR

&#x20;   U\[Local port-forward] --> S\[ClusterIP Service]

&#x20;   S --> P1\[Django Pod 1]

&#x20;   S --> P2\[Django Pod 2]

&#x20;   P1 --> M\[MySQL Service]

&#x20;   P2 --> M

&#x20;   M --> ST\[MySQL StatefulSet]

&#x20;   ST --> V\[(PVC)]

```



\### Prepare the local cluster



Start Docker Desktop first. The project used Minikube with the Docker driver and approximately 2200 MB of memory and two CPUs. Adjust resources to your machine. Avoid running both raw and Helm stacks simultaneously on a memory-constrained laptop.



```cmd

minikube start --driver=docker --memory=2200 --cpus=2

kubectl get nodes

kubectl get namespaces

```



\### Deploy raw manifests



The `kubernetes/` directory contains the raw manifests and a secret example. Before applying them, create the `cloudops` namespace if it does not exist, prepare an ignored Secret manifest from the example, and ensure it includes `DB\_PASSWORD`, the MySQL root password under the key expected by the StatefulSet, and `DJANGO\_SECRET\_KEY`. Generate unique values and keep them private. Kubernetes Secrets are base64-encoded, not inherently encrypted.



Check that the Django Deployment references a compatible secured image and that its secret references match the actual Secret. Older image tags and the example Secret may need updating. The post-hardening raw deployment still requires runtime validation.



```cmd

kubectl get namespace cloudops

kubectl apply -f kubernetes/

kubectl get pods,svc,pvc -n cloudops

kubectl rollout status deployment/cloudops-web -n cloudops

kubectl exec -n cloudops deployment/cloudops-web -- python manage.py migrate --noinput

kubectl port-forward svc/cloudops-service 8002:80 -n cloudops

```



Run the apply command only after preparing the namespace, Secret and compatible image. Open http://localhost:8002. If a Pod is pending or restarting, inspect events and logs before proceeding.



\### Scaling and recovery exercises



```cmd

kubectl scale deployment/cloudops-web --replicas=4 -n cloudops

kubectl get pods -n cloudops

kubectl scale deployment/cloudops-web --replicas=2 -n cloudops

kubectl rollout history deployment/cloudops-web -n cloudops

```



Deleting a disposable Django Pod allows the Deployment controller to create a replacement. Rolling updates replace replicas progressively; `kubectl rollout undo deployment/cloudops-web -n cloudops` restores a previous Deployment revision when available. Check image and database compatibility first. The MySQL PVC preserves data across ordinary Pod recreation; deleting it can destroy data. Horizontal Pod Autoscaling is not implemented.



\## 13. Helm



Helm packages Kubernetes resources into charts. A chart contains templates and default values. A release is an installed instance of a chart. Helm upgrades and rollbacks manage release revisions.



The custom chart at `helm/cloudops` templates the Django Deployment and Service, MySQL StatefulSet and Service, and ConfigMap. Values control the image, replicas, ports, resources and existing Secret name.



```cmd

helm lint helm/cloudops

helm template cloudops helm/cloudops

helm list -n cloudops-helm

```



The local secured-image exercise used the existing `cloudops` release and `cloudops-secret` in the `cloudops-helm` namespace. Ensure that Secret contains all required keys, including `DJANGO\_SECRET\_KEY`, before upgrading. For a new release, create the namespace and matching Secret first, then use `helm upgrade --install` with the appropriate values.



```cmd

minikube image load cloudops:secure-v1

helm upgrade cloudops helm/cloudops -n cloudops-helm --reuse-values --set image.repository=cloudops --set-string image.tag=secure-v1 --set image.pullPolicy=Never

kubectl rollout status deployment/cloudops-web -n cloudops-helm --timeout=180s

kubectl get pods,pvc -n cloudops-helm

kubectl exec -n cloudops-helm deployment/cloudops-web -- python manage.py check

helm history cloudops -n cloudops-helm

kubectl port-forward svc/cloudops-service 8002:80 -n cloudops-helm

```



Build the local image first as described in the Docker section. Run migrations for a fresh database before testing the UI. The upgrade uses a local image override; chart defaults should be reviewed before a fresh installation. A rollback requires a known revision and compatible database schema.



\## 14. Maven



Maven manages Java dependencies and build lifecycles using a `pom.xml`. The separate Java example at `maven/cloudops-java` demonstrates a second Jenkins CI workflow, independent of Django.



```cmd

cd maven\\cloudops-java

mvn clean compile

mvn test

mvn package

mvn clean install

java -cp target/cloudops-java-1.0-SNAPSHOT.jar com.cloudops.App

```



| Phase | Purpose |

|---|---|

| clean | Remove previous build output |

| compile | Compile Java source |

| test | Execute unit tests |

| package | Produce a JAR |

| install | Place the artifact in the local Maven repository |



The sample uses Java release 17 and JUnit 5. The local exercise produced a successful build and one passing test. The separate Jenkins job uses `maven/cloudops-java/Jenkinsfile` and archives the JAR and test results. Maven is not required to build the Python application.



\## 15. Monitoring



Monitoring measures system health and resource usage. Node Exporter exposes Linux metrics, Prometheus periodically pulls them and stores time-series data, and Grafana queries Prometheus to visualize trends.



```mermaid

flowchart LR

&#x20;   H\[EC2 host] --> N\[Node Exporter :9100]

&#x20;   N -->|Scrape every 15s| P\[Prometheus :9090]

&#x20;   P -->|PromQL queries| G\[Grafana :3000]

```



The monitoring stack is separate from the application Compose stack, under `\~/cloudops-monitoring` on EC2. Repository configuration is maintained in `monitoring/`. Services use loopback bindings with host networking. Prometheus retention is configured for seven days and a 1 GB size limit. Grafana and Prometheus use persistent volumes.



On EC2:



```bash

cd \~/cloudops-monitoring

docker compose ps

curl -s http://127.0.0.1:9090/-/healthy

```



For a new monitoring installation, review the Compose file, create its ignored `.env` with a unique `GRAFANA\_ADMIN\_PASSWORD`, then run `docker compose up -d`. Changing an environment variable does not necessarily rotate the password in an existing Grafana database; use the supported password change mechanism.



Through the SSH tunnel, open Prometheus at http://localhost:9090/targets and check both Prometheus and Node Exporter targets. In Grafana, configure the Prometheus data source using `http://127.0.0.1:9090` for this host-network deployment. Import Node Exporter Full dashboard ID 1860.



\### Example PromQL queries



| Metric | Query |

|---|---|

| Target availability | `up` |

| CPU utilization % | `100 - 100 \* avg by(instance) (rate(node\_cpu\_seconds\_total{mode="idle"}\[5m]))` |

| Memory utilization % | `100 \* (1 - node\_memory\_MemAvailable\_bytes / node\_memory\_MemTotal\_bytes)` |

| Root filesystem utilization % | `100 \* (1 - node\_filesystem\_avail\_bytes{mountpoint="/"} / node\_filesystem\_size\_bytes{mountpoint="/"})` |

| Network received bytes/sec | `rate(node\_network\_receive\_bytes\_total\[5m])` |

| Uptime in seconds | `time() - node\_boot\_time\_seconds` |



This is infrastructure monitoring, not Django request tracing, application latency monitoring or alerting. Alertmanager and application-specific metrics remain future work.



\## 16. Security



Security is a continuous process rather than a single completed task. The project applies several controls to reduce exposure.



| Control | Purpose |

|---|---|

| SSH restricted by Security Group | Reduce unauthorized network access |

| Loopback service bindings | Avoid directly exposing application and administration ports |

| SSH tunneling | Encrypted access for authorized operators |

| IAM role and IMDSv2 | Reduce reliance on static AWS credentials |

| Environment-based Django secret | Keep signing material out of source code |

| DEBUG=False on EC2 | Avoid detailed error pages exposing internals |

| Restricted ALLOWED\_HOSTS | Reject unexpected HTTP hostnames |

| Database service isolation | Avoid publishing MySQL to the internet |

| Jenkins credentials | Avoid embedding registry tokens in pipeline source |

| Git/Docker exclusions | Keep secrets out of commits and build context |

| Kubernetes Secrets | Separate sensitive values from ordinary configuration |

| WhiteNoise and security middleware | Static file handling and selected HTTP protections |



\### Django audit



```bash

cd \~/cloudops-deployment

docker compose exec -T web python manage.py check --deploy

docker compose exec -T web python manage.py shell -c "from django.conf import settings; print('DEBUG:', settings.DEBUG); print('ALLOWED\_HOSTS:', settings.ALLOWED\_HOSTS); print('SECRET\_KEY\_LENGTH:', len(settings.SECRET\_KEY))"

```



The EC2 audit decreased from eight reported issues to four. The runtime verification showed DEBUG false, localhost and 127.0.0.1 as allowed hosts, and a 64-character secret key. The remaining four issues are expected to be HTTPS-related; their exact identifiers still need confirmation. HTTPS-dependent settings remain disabled because the demonstration uses HTTP inside an SSH tunnel. An SSH tunnel does not replace HTTPS for a public web service.



\### Outstanding security work



Rotate any previously exposed credentials, including database credentials, using the actual database account management process and update dependent services. Merely editing `.env` does not change an initialized MySQL account. Review Git history for accidental exposure, restrict root credentials to database services, and remember that Docker group access is effectively privileged host access. Production deployment needs a production WSGI server, TLS, backup and restore testing, and additional security checks. Never publish secret values in logs or screenshots.



\## 17. Testing



\### Manual EC2 application acceptance tests



The project author reported passing all ten checks after the security update.



| Test | Reported result |

|---|---|

| Login page | Pass |

| CSS and UI | Pass |

| Registration | Pass |

| Login | Pass |

| Dashboard | Pass |

| Project creation | Pass |

| Deployment record creation | Pass |

| Deployment history | Pass |

| Existing database records retained | Pass |

| Logout | Pass |



\### Infrastructure validation



Docker image builds, Jenkins pipeline execution, Terraform validation, Ansible repeatability, Kubernetes scaling and recovery, Helm upgrades, Maven unit testing and monitoring persistence were exercised during project development. The standalone Kubernetes deployment needs revalidation with the hardened image and updated secrets. Manual UI checks and Python syntax validation are not a substitute for comprehensive automated integration tests.



\## 18. Troubleshooting



| Symptom | Likely cause | First action |

|---|---|---|

| SSH key not accessible | Windows key path used inside Ubuntu | Exit to Windows CMD and use the correct local key path |

| Permission denied (publickey) | Wrong key, username or server | Verify EC2 username, key and current address |

| Browser cannot reach localhost:8001 | Missing or closed SSH tunnel | Reopen tunnel from Windows CMD |

| Docker daemon unavailable | Docker Desktop stopped | Start Docker Desktop and check `docker version` |

| Django missing secret key | Runtime environment not passed | Check variable presence without printing its value |

| MySQL connection refused | DB not ready or wrong hostname | Inspect Compose health and DB\_HOST |

| Old image still running | Deployment did not update the container | Compare Jenkins build tag and `docker inspect` output |

| Kubernetes ImagePullBackOff | Missing image or wrong tag | Check Pod events, image reference and pull policy |

| Kubernetes CrashLoopBackOff | Application startup failure | Inspect `kubectl logs` and `kubectl describe pod` |

| Kubernetes Pod Pending | Resource or storage constraint | Check node capacity, PVC and scheduling events |

| Prometheus target DOWN | Exporter not reachable | Check monitoring containers and scrape configuration |

| Ansible unreachable | SSH or inventory mismatch | Verify SSH connectivity and current inventory |



Useful diagnostic commands (run in the relevant environment):



```bash

docker compose ps

docker compose logs --tail=50 web

kubectl get events -n cloudops --sort-by=.lastTimestamp

kubectl logs -n cloudops deployment/cloudops-web --tail=50

```



Inspect logs privately and redact credentials before sharing. Do not delete volumes or reset infrastructure as a first troubleshooting step.



\## 19. Repository structure



```text

CloudLaunch/

├── accounts/                # Authentication and dashboard

├── projects/                # Project management

├── deployments/             # Deployment records

├── config/                  # Django configuration

├── templates/               # HTML templates

├── terraform/               # AWS networking lab

├── ansible/                 # Server configuration automation

├── kubernetes/              # Raw Kubernetes manifests

├── helm/cloudops/           # Helm chart

├── maven/cloudops-java/     # Separate Java CI exercise

├── monitoring/              # Monitoring Compose configuration

├── Dockerfile               # Application image build

├── docker-compose.yml       # Local multi-container setup

├── Jenkinsfile              # Application CI/CD pipeline

├── requirements.txt         # Python dependencies

├── manage.py                # Django CLI

├── .gitignore               # Version control exclusions

├── .dockerignore            # Docker build context exclusions

└── README.md                # Project documentation

```



This is a high-level directory map, not an exhaustive file listing. The EC2 deployment and monitoring runtime directories contain private configuration that is not included in Git.



\## 20. Screenshots



Add actual screenshots to `docs/screenshots/` after removing private information. Suggested evidence:



| Screenshot | What it demonstrates |

|---|---|

| dashboard.png | Working application dashboard |

| deployments.png | Deployment record history |

| jenkins-pipeline.png | Successful automated pipeline |

| docker-hub.png | Versioned images |

| kubernetes-pods.png | Running Pods and Services |

| helm-release.png | Helm release status |

| prometheus-targets.png | Healthy scrape targets |

| grafana-dashboard.png | Live infrastructure metrics |



Once a file exists, embed it using Markdown, for example `!\[CloudOps dashboard](docs/screenshots/dashboard.png)`. Screenshots are not included in this documentation draft.



\## 21. Limitations and roadmap



| Current limitation | Proposed enhancement |

|---|---|

| Deployment records do not provision infrastructure | Implement authenticated deployment execution with authorization and audit logs |

| Django development server | Gunicorn and Nginx |

| No public HTTPS | TLS certificates and HTTPS configuration |

| Basic CI validation | Automated unit/integration tests and security scanning |

| No automatic rollback | Version-aware rollback and migration safeguards |

| Local Kubernetes only | Managed Kubernetes deployment such as EKS |

| Manual scaling | Horizontal Pod Autoscaler |

| Separate Terraform lab | Manage application infrastructure with reviewed IaC |

| Infrastructure metrics only | Application metrics, alerts and tracing |

| SMTP backend without verified delivery | Configure and test email delivery |

| Persistent storage without verified backup/restore | Scheduled backups and restore drills |

| Outstanding credential rotation and raw Kubernetes revalidation | Complete security and reproducibility checks |



The project is a functional learning and portfolio demonstration, not a fully production-ready platform.



\## 22. Learning outcomes



This project demonstrates how to package a web application, automate builds, deploy on Linux, configure AWS networking, manage infrastructure as code, orchestrate containers, troubleshoot deployment failures and monitor host resources.



\### Interview discussion guide



\- Why use Docker? To package dependencies consistently and make deployments repeatable.

\- Why use Jenkins? To automate checkout, build, validation, publication and deployment.

\- Why use a volume? To preserve database data across container replacement.

\- Why use Terraform and Ansible? Terraform provisions infrastructure; Ansible configures and verifies systems.

\- Why use Kubernetes and Helm? Kubernetes manages workloads; Helm packages and manages their configuration and release history.

\- Why use Prometheus and Grafana? Prometheus collects metrics; Grafana visualizes them.

\- How is the application secured? Restricted network exposure, SSH tunnels, environment-based secrets and hardened Django settings, with production TLS and other improvements still pending.



\## Author



\*\*Anjal K\*\* — B.Tech Computer Science and Engineering, 2026 graduate. Aspiring DevOps and Cloud Engineer.



GitHub: https://github.com/anjalk591-in



\*\*Project status:\*\* Core EC2 application and CI/CD workflow implemented and manually tested; additional DevOps labs demonstrated. Production hardening and further automation remain planned.



