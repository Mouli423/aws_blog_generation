# Serverless GenAI Blog Generator using AWS & Amazon Bedrock

## Project Overview

- This project is a serverless Generative AI application built on AWS that automatically generates high-quality blog posts using Amazon Bedrock and stores the generated content in Amazon S3.

- The application follows a fully serverless architecture using API Gateway (HTTP API) and AWS Lambda, making it scalable, cost-efficient, and production-ready.

## Architecture Overview

### Request Flow:

A client sends an HTTP request with a blog topic using Postman.

API Gateway (HTTP API) receives the request.

AWS Lambda processes the request and invokes Amazon Bedrock.

Amazon Bedrock (Meta Llama 3 model) generates the blog content.

The generated blog is stored as a .txt file in Amazon S3.

The generated content is returned in the API response.

### AWS Services Used:

Amazon API Gateway (HTTP API)

AWS Lambda

Amazon Bedrock (Meta Llama 3)

Amazon S3

AWS IAM

Postman (for testing)