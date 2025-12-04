
## Сборка docker образа

```commandline
docker build --no-cache --squash -t python_2025_29 -f Dockerfile .
```

## Запуск docker образа (с использованием GPU)

```commandline
docker run -it --gpus all -p 8223:8223 python_2025_29 uv run /server.py
```

(понадобится около 2 Гб на GPU)


## Тестирование (с хостовой машины)

```commandline
curl --header "Content-Type: application/json" \
  --request GET \
  http://localhost:8223/health

curl --header "Content-Type: application/json" \
  --request GET \
  --data '{"question":"What is the size of a whale?"}' \
  http://localhost:8223/answer

curl --header "Content-Type: application/json" \
  --request GET \
  --data '{"question":"When was devonian period?"}' \
  http://localhost:8223/answer
```







