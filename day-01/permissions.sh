
# day-01/permissions.sh - run in Linux, WSL or Colab: bash day-01/permissions.sh

mkdir -p lab && cd lab

echo "my secret" > secret.txt
echo "hello team" > shared.txt

chmod 600 secret.txt
chmod 644 shared.txt

ls -l secret.txt shared.txt | awk '{print $1, $NF}'

echo "secret.txt as a number: $(stat -c %a secret.txt)"
echo "shared.txt as a number: $(stat -c %a shared.txt)"
