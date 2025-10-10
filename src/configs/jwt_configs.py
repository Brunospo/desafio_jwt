import os

jwt_infos = {
  "KEY": os.getenv("KEY"),
  "ALGORITHM": os.getenv("ALGORITHM"),
  "JWT_MINUTS": os.getenv("JWT_MINUTS")
}
