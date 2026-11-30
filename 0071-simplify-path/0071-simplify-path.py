class Solution:
    def simplifyPath(self, path: str) -> str:
        temp = path.split('/')
        res_path = []
        for unit in temp:
            if unit == '..':
                if res_path: res_path.pop()
            elif unit == '.' or not unit:
                continue
            else:
                res_path.append(unit)
        return '/' + '/'.join(res_path)
