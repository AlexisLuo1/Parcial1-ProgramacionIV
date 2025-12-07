
import json
import os
from typing import List, Dict, Optional


class Storage:
    def __init__(self, filename='data.json'):
        self.filename = filename
        self._ensure_file()
        self._data = self._load()

    def _ensure_file(self):
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump([], f, ensure_ascii=False, indent=2)

    def _load(self) -> List[Dict]:
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return []

    def _save(self):
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self._data, f, ensure_ascii=False, indent=2)

    def _next_id(self) -> int:
        if not self._data:
            return 1
        mx = max(item.get('id', 0) for item in self._data)
        return mx + 1

    def add_item(self, item: Dict) -> Dict:
        item = item.copy()
        item['id'] = self._next_id()
        self._data.append(item)
        self._save()
        return item

    def list_items(self) -> List[Dict]:
        return list(self._data)

    def get_by_id(self, ident: int) -> Optional[Dict]:
        for it in self._data:
            if it.get('id') == ident:
                return it
        return None

    def search_by_name(self, q: str) -> List[Dict]:
        ql = q.lower()
        return [it for it in self._data if ql in it.get('name', '').lower()]

    def search_by_category(self, q: str) -> List[Dict]:
        ql = q.lower()
        return [it for it in self._data if ql in it.get('category', '').lower()]

    def update_item(self, ident: int, updates: Dict) -> bool:
        for idx, it in enumerate(self._data):
            if it.get('id') == ident:
                self._data[idx] = {**it, **updates}
                self._save()
                return True
        return False

    def delete_by_id(self, ident: int) -> bool:
        for idx, it in enumerate(self._data):
            if it.get('id') == ident:
                del self._data[idx]
                self._save()
                return True
        return False
