from fastapi import FastAPI
from starlette.routing import Mount


class ExtendedFastAPI(FastAPI):
    def updated_sub_app_links_description(self):
        links = [f"- [{r.app.title}]({r.path}/docs)" for r in self.router.routes if isinstance(r, Mount) and r.app]
        if links:
            self.description = f"{self.description}\nSub app docs:\n {'\n'.join(links)}\n"
