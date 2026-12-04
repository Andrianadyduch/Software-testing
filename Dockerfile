FROM jenkins/jenkins:lts

USER root

RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-venv \
    chromium \
    chromium-driver \
    curl \
    && rm -rf /var/lib/apt/lists/*

RUN curl -fL \
    https://repo.maven.apache.org/maven2/io/qameta/allure/allure-commandline/2.32.0/allure-commandline-2.32.0.tgz \
    -o /tmp/allure.tgz \
    && tar -xzf /tmp/allure.tgz -C /opt/ \
    && rm /tmp/allure.tgz

ENV PATH="/opt/allure-2.32.0/bin:${PATH}"

USER jenkins
