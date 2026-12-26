
pipeline {
    agent any

    environment {
        DOCKER_IMAGE = 'anjal591/cloudops'
        IMAGE_TAG = "${BUILD_NUMBER}"
        DEPLOY_DIR = '/home/ubuntu/cloudops-deployment'
    }

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
        timestamps()
    }

    stages {

        stage('Checkout Source Code') {
            steps {
                checkout scm
            }
        }

        stage('Verify Environment') {
            steps {
                sh 'git --version'
                sh 'docker --version'
                sh 'docker compose version'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build -t $DOCKER_IMAGE:$IMAGE_TAG .
                    docker tag $DOCKER_IMAGE:$IMAGE_TAG $DOCKER_IMAGE:latest
                '''
            }
        }

        stage('Validate Application') {
            steps {
                sh '''
                    docker run --rm $DOCKER_IMAGE:$IMAGE_TAG \
                        python -m compileall -q /app
                '''
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x

                        export DOCKER_CONFIG="$(mktemp -d)"
                        trap 'rm -rf "$DOCKER_CONFIG"' EXIT

                        printf '%s' "$DOCKER_TOKEN" | \
                            docker login -u "$DOCKER_USER" --password-stdin

                        docker push $DOCKER_IMAGE:$IMAGE_TAG
                        docker push $DOCKER_IMAGE:latest

                        docker logout
                    '''
                }
            }
        }

        stage('Deploy Application') {
            steps {
                sh '''
                    cd "$DEPLOY_DIR"

                    docker compose up -d --wait db

                    docker compose run --rm --no-deps web \
                        python manage.py migrate --noinput

                    docker compose up -d --no-build --pull never web

                    docker compose ps
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                    cd "$DEPLOY_DIR"

                    docker compose exec -T web \
                        python manage.py check

                    for attempt in $(seq 1 15); do
                        STATUS=$(curl -s -o /dev/null \
                            -w "%{http_code}" \
                            http://127.0.0.1:8000/accounts/login/ || true)

                        if [ "$STATUS" = "200" ]; then
                            echo "CloudOps application is healthy"
                            exit 0
                        fi

                        echo "Waiting for application: $attempt"
                        sleep 5
                    done

                    docker compose logs --tail=30 web
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'CloudOps CI/CD pipeline completed successfully!'
            echo 'Application deployed successfully on AWS EC2.'
        }

        failure {
            echo 'CloudOps pipeline failed. Check Console Output.'
        }

        always {
            echo 'Pipeline execution completed.'
        }
    }
}
