output "vpc_id" {
  value = aws_vpc.cloudops.id
}

output "public_subnet_id" {
  value = aws_subnet.public.id
}

output "private_subnet_id" {
  value = aws_subnet.private.id
}

output "internet_gateway_id" {
  value = aws_internet_gateway.cloudops.id
}

output "security_group_id" {
  value = aws_security_group.cloudops.id
}