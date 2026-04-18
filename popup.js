/**
 * PyLog Beautifier - 将Python对象的repr输出格式化为易读的缩进格式
 *
 * 功能：
 * 1. 预处理：压缩多余空格
 * 2. 处理引号逻辑
 * 3. 空容器处理：{}, [], ()
 * 4. 处理括号换行和缩进
 * 5. 处理逗号换行
 * 6. 处理等号格式化
 * 7. 清理多余空行
 */

// DOM 元素
const formatBtn = document.getElementById('formatBtn');
const copyBtn = document.getElementById('copyBtn');
const statusEl = document.getElementById('status');
const previewEl = document.getElementById('preview');
const previewContentEl = document.getElementById('previewContent');

// 存储格式化结果
let formattedResult = '';

/**
 * 格式化 Python repr 输出
 * @param {string} text - 输入的Python repr文本
 * @returns {string} - 格式化后的文本
 */
function formatPythonRepr(text) {
  // 1. 预处理：压缩多余空格
  text = text.replace(/\s+/g, ' ').trim();

  let formatted = '';
  let indentLevel = 0;
  const indentStr = '    ';
  let i = 0;
  let inQuotes = null;

  while (i < text.length) {
    const char = text[i];

    // 处理引号逻辑
    if ((char === "'" || char === '"') && (i === 0 || text[i - 1] !== '\\')) {
      if (inQuotes === char) {
        inQuotes = null;
      } else if (!inQuotes) {
        inQuotes = char;
      }
    }

    if (inQuotes) {
      formatted += char;
    } else {
      // 空容器处理逻辑
      // 检查是否是 {}, [], () 这种空结构
      if (i + 1 < text.length) {
        const pair = text.substring(i, i + 2);
        if (pair === '{}' || pair === '[]' || pair === '()') {
          formatted += pair;
          i += 2; // 跳过这两个字符
          continue;
        }
      }

      if (char === '(' || char === '[' || char === '{') {
        indentLevel++;
        formatted += char + '\n' + indentStr.repeat(indentLevel);
      } else if (char === ')' || char === ']' || char === '}') {
        indentLevel--;
        formatted = formatted.trimRight() + '\n' + indentStr.repeat(indentLevel) + char;
      } else if (char === ',') {
        formatted += char + '\n' + indentStr.repeat(indentLevel);
        if (i + 1 < text.length && text[i + 1] === ' ') {
          i++;
        }
      } else if (char === '=') {
        formatted += ' = ';
      } else {
        formatted += char;
      }
    }
    i++;
  }

  // 清理多余空行
  return formatted.replace(/\n\s*\n/g, '\n');
}

/**
 * 显示状态消息
 * @param {string} message - 消息内容
 * @param {string} type - 消息类型 ('success' 或 'error')
 */
function showStatus(message, type) {
  statusEl.textContent = message;
  statusEl.className = `status ${type}`;
}

/**
 * 隐藏状态消息
 */
function hideStatus() {
  statusEl.className = 'status';
}

/**
 * 显示预览
 * @param {string} content - 预览内容
 */
function showPreview(content) {
  previewContentEl.textContent = content;
  previewEl.classList.add('show');
  copyBtn.style.display = 'block';
}

/**
 * 隐藏预览
 */
function hidePreview() {
  previewEl.classList.remove('show');
  copyBtn.style.display = 'none';
}

/**
 * 从剪贴板读取内容
 * @returns {Promise<string>}
 */
async function readClipboard() {
  try {
    const text = await navigator.clipboard.readText();
    return text;
  } catch (err) {
    throw new Error('无法读取剪贴板，请确保已授权剪贴板访问权限');
  }
}

/**
 * 写入内容到剪贴板
 * @param {string} text - 要写入的内容
 */
async function writeClipboard(text) {
  try {
    await navigator.clipboard.writeText(text);
  } catch (err) {
    throw new Error('无法写入剪贴板');
  }
}

/**
 * 主格式化函数
 */
async function format() {
  hideStatus();
  hidePreview();
  formattedResult = '';

  try {
    // 1. 读取剪贴板
    const text = await readClipboard();

    if (!text || !text.trim()) {
      throw new Error('剪贴板为空，请先复制Python对象的repr输出');
    }

    // 2. 格式化文本
    formattedResult = formatPythonRepr(text);

    // 3. 写入剪贴板
    await writeClipboard(formattedResult);

    // 4. 显示成功状态和预览
    const lineCount = formattedResult.split('\n').length;
    showStatus(`✅ 格式化成功！已复制到剪贴板（${lineCount} 行）`, 'success');
    showPreview(formattedResult);

  } catch (err) {
    showStatus(`❌ ${err.message}`, 'error');
  }
}

/**
 * 复制结果到剪贴板
 */
async function copyResult() {
  if (!formattedResult) {
    showStatus('❌ 没有可复制的结果', 'error');
    return;
  }

  try {
    await writeClipboard(formattedResult);
    showStatus('✅ 已复制到剪贴板', 'success');
  } catch (err) {
    showStatus(`❌ ${err.message}`, 'error');
  }
}

// 绑定事件
formatBtn.addEventListener('click', format);
copyBtn.addEventListener('click', copyResult);
