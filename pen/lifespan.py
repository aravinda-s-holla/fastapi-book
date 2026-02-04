from re import S
from sqlalchemy import text

from pen.database import Base, engine

async def startup():
    # Base.metadata.create_all(bind=engine)
    with engine.begin() as conn:
        conn.execute(
            text("""
            CREATE TABLE IF NOT EXISTS pen_items (
                id INTEGER,
                name VARCHAR(255) NOT NULL,
                brand VARCHAR,
                price DOUBLE,
                is_active BOOLEAN DEFAULT FALSE
            )
            """)
        )

# class Solution:
#     def lengthOfLongestSubstring(self, s: str) -> int:
#         ans = 0
#         end = 0
#         start = 0
#         N = len(s)
#         m= {}
#         while end < N and start <= end:
#             if s[end] not in m:
#                 m[s[end]] = end
#                 end += 1
#             else:
#                 m.pop(s[start])
#                 m[s[end]] = end
#                 start += 1

#             ans = max(ans, end -start + 1)
#         return ans

# s = Solution()
# print(s.lengthOfLongestSubstring("pwwkew"))
