import boto3
import botocore.config
import json
from datetime import datetime

def blog_generation_bedrock(blogtopic):
    
    prompt=f"""
        Human: Write a 500 word blog post on topic {blogtopic}.
        Assistant:
        """
    
    payload={
    "prompt": prompt,
    "temperature": 0.8,
    "top_p": 0.8,
    "max_gen_len": 500
    }

    body=json.dumps(payload)

    model_id="meta.llama3-70b-instruct-v1:0"

    try:
        bedrock=boto3.client("bedrock-runtime",region_name="us-east-1",
                             config=botocore.config.Config(read_timeout=200,retries={'max_attempts':3}))
        response=bedrock.invoke_model(body=body,modelId=model_id)
        response_content=response.get('body').read()
        response_data=json.loads(response_content)
        print(response_data)
        blog_details=response_data['generation']
        return blog_details
    except Exception as e:
        print(f'Error generating the blog: {e}')
        return ''
    
def save_blog_details(s3_key,s3_bucket,generation_blog):
    s3=boto3.client('s3')

    try:
        s3.put_object(Bucket=s3_bucket,key=s3_key,Body=generation_blog)
        print('Blog saved to s3')

    except Exception as e:
        print(f'Error occured {e} while saving the blog to s3')


def lambda_handler(event,context):
    event=json.loads(event['body'])
    blogtopic=event['blog_topic']

    generate_blog=blog_generation_bedrock(blogtopic=blogtopic)

    if generate_blog:
        current_time=datetime.now().strftime('%H%M%S')
        s3_key=f'blog-output/{current_time}.txt'
        s3_bucket="bedrockblogpost"
        save_blog_details(s3_key,s3_bucket,generate_blog)

    else:
        print('No blog was generated')

    return{
        'statusCode':200,
        'body':json.dumps({"topic": blogtopic, "content": generate_blog})
    }