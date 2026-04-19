pip install inference-sdk

# 1. Import the library
from inference_sdk import InferenceHTTPClient

# 2. Connect to your workspace
client = InferenceHTTPClient(
  api_url="https://serverless.roboflow.com",
  api_key="API_KEY"
)

# 3. Run your workflow on an image
result = client.run_workflow(
  workspace_name="bhavyasri-pedapatnam",
  workflow_id="<YOUR_WORKFLOW_ID>",
  images={
    "image": "YOUR_IMAGE.jpg"  # Path to your image file
  },
  parameters={
    "classes": "- Auto-orientation of pixel data (with EXIF-orientation stripping), - collaborate with your team on computer vision projects, - Randomly crop between 0 and 20 percent of the image"
  },
  use_cache=True  # cache workflow definition for 15 minutes
)

# 4. Get your results
print(result)
