terraform {
  backend "s3" {
    bucket       = "sanjaipk-greengrid-tfstate-868859238853"
    key          = "greengrid-energy/dev/terraform.tfstate"
    region       = "ap-south-1"
    encrypt      = true
    use_lockfile = true
    profile      = "terraform-lab"
  }
}