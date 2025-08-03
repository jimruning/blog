# 博客项目开发计划

---

### **第一阶段：项目初始化与核心模型建立 (Project Setup & Core Models)**

这个阶段的目标是搭建项目骨架，定义好数据结构，并确保后台可以正常访问和管理数据。

- [x] **环境准备**:
    - [x] 安装 Python。
    - [x] 创建并激活 Python 虚拟环境。
    - [x] 使用 pip 安装 Django。
- [x] **创建 Django 项目**:
    - [x] 创建名为 `blog_project` 的 Django 项目。
    - [x] 创建名为 `posts` 的 Django 应用来处理博客文章相关的功能。
- [x] **数据库与模型设计**:
    - [x] 在 `settings.py` 中确认数据库配置为 SQLite (默认配置)。
    - [x] 在 `posts/models.py` 中定义核心数据模型：
        - `Category` (分类): 包含 `name` 字段。
        - `Tag` (标签): 包含 `name` 字段。
        - `Post` (文章): 包含 `title` (标题), `content` (内容), `created_time` (创建时间), `modified_time` (修改时间), `category` (外键关联到 Category), `tags` (多对多关联到 Tag) 等字段。
- [x] **数据库迁移**:
    - [x] 运行 `makemigrations` 和 `migrate` 命令，根据模型定义在 SQLite 数据库中创建相应的数据表。
- [x] **后台管理配置**:
    - [x] 在 `posts/admin.py` 中注册 `Post`, `Category`, `Tag` 模型。
    - [x] 创建一个超级用户 (`createsuperuser`) 以便登录后台。

---

### **第二阶段：前端基础与首页开发 (Frontend Basics & Homepage)**

此阶段专注于搭建前端展示的基础，并完成博客首页的开发。

- [x] **创建基础模板**:
    - [x] 创建一个 `base.html` 基础模板。
- [x] **首页视图与模板**:
    - [x] 创建 `index` 视图函数。
    - [x] 创建 `index.html` 模板。
- [x] **URL 配置**:
    - [x] 配置项目的 URL，将根路径 `/` 指向 `index` 视图。
- [x] **基础样式**:
    - [x] 编写基础的 CSS (`style.css`)。

---

### **第三阶段：文章详情、分类和标签页面 (Post Detail, Category & Tag Pages)**

这个阶段的目标是让用户能够查看单篇文章的完整内容，并能按分类和标签筛选文章。

- [x] **文章详情页**:
    - [x] 创建 `post_detail` 视图。
    - [x] 创建 `detail.html` 模板。
    - [x] 配置 URL，例如 `/post/<int:post_id>/`。
- [x] **分类文章列表页**:
    - [x] 创建 `category_view` 视图。
    - [x] 创建 `category.html` 模板。
    - [x] 配置 URL，例如 `/category/<str:category_name>/`。
- [x] **标签文章列表页**:
    - [x] 创建 `tag_view` 视图。
    - [x] 创建 `tag.html` 模板。
    - [x] 配置 URL，例如 `/tag/<str:tag_name>/`。
- [x] **页面链接**:
    - [x] 在首页和详情页，将分类和标签的名称设置为链接。

---

### **第四阶段：实现搜索功能 (Search Functionality)**

此阶段为博客增加全文搜索功能。

- [x] **创建搜索表单**:
    - [x] 在 `base.html` 的导航栏中添加一个搜索框表单。
- [x] **创建搜索视图**:
    - [x] 创建 `search_view` 视图。
- [x] **创建搜索结果页**:
    - [x] 创建 `search_results.html` 模板。
    - [x] 配置 URL，例如 `/search/`。

---

### **第五阶段：样式美化与最终测试 (Styling & Final Testing)**

最后阶段是完善用户体验和修复潜在问题。

- [x] **CSS/JS 增强**:
    - [x] 使用 CSS 进一步美化页面。
    - [ ] 引入少量 JavaScript 来增强用户交互。
- [x] **功能完善**:
    - [x] 为文章列表添加分页功能。
    - [x] 优化后台管理界面。
- [ ] **全面测试**:
    - [x] 测试所有功能。
    - [x] 测试网站的响应式表现。

---

### **第六阶段：用户认证功能 (User Authentication)**

此阶段为博客增加用户注册和登录功能。

- [x] **创建用户应用**:
    - [x] 创建名为 `users` 的 Django 应用。
- [x] **用户注册**:
    - [x] 创建用户注册视图和模板。
    - [x] 配置 URL 路由。
- [x] **用户登录**:
    - [x] 创建用户登录视图和模板。
    - [x] 配置 URL 路由。
- [x] **用户登出**:
    - [x] 创建用户登出视图。
    - [x] 配置 URL 路由。
- [x] **导航栏链接**:
    - [x] 在 `base.html` 的导航栏中添加注册、登录和登出的链接。
