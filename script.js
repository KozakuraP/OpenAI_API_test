
/* =========================================
   案件一覧管理
   ========================================= */

/*
    DOM要素の取得

    HTML側に用意した操作部品を取得します。
*/

const caseList = document.querySelector(".case-list");

const sortSelect = document.querySelector("#sort-select");
const sortOrder = document.querySelector("#sort-order");
const pageSizeSelect = document.querySelector("#page-size");

const resultInfo = document.querySelector("#result-info");

const prevButton = document.querySelector("#prev-page");
const nextButton = document.querySelector("#next-page");

const pageNumbers = document.querySelector("#page-numbers");
const pageInfo = document.querySelector("#page-info");

/*
    状態管理

    currentPage:
        現在表示しているページ

    sortedCards:
        ソート後の案件カード配列

    originalCards:
        HTMLに最初から存在する案件カード配列
*/

const originalCards = Array.from(
    caseList.querySelectorAll(".case-card")
);

let currentPage = 1;

let sortedCards = [...originalCards];

/* =========================================
   1. ソート処理
   ========================================= */

/*
    カードから各種情報を取得します。

    この部分はHTMLの構造に依存します。
    JSONから直接値を取得する構成に変更する場合は
    ここを書き換えてください。
*/

function getCardValue(card, type) {

    // 優先度
    if (type === "priority") {

        const text = card.querySelector(".priority").textContent;

        // 文字列から数字を取得
        return Number(text.match(/\d+/)?.[0] ?? 0);
    }

    // 応募期間
    if (type === "start" || type === "end") {

        const details = card.querySelectorAll(".detail-item");

        // 応募期間のdetail-itemを探す
        for (const detail of details) {

            if (detail.querySelector(".detail-label")
                ?.textContent.includes("応募期間")) {

                // YYYY-MM-DD形式の日付を取得
                const dates = detail.textContent.match(
                    /\d{4}-\d{2}-\d{2}/g
                ) || [];

                // startなら最初、endなら最後
                return type === "start"
                    ? (dates[0] || "")
                    : (dates[dates.length - 1] || "");
            }
        }

        return "";
    }

    // タイトル
    if (type === "title") {

        return card.querySelector(".case-title")
            .textContent.trim();
    }

    return "";
}

/*
    ソート実行
*/

function sortCards() {

    // 選択中のソート条件
    const type = sortSelect.value;

    // asc = 昇順
    // desc = 降順
    const order = sortOrder.value;

    // 元の配列を変更せずコピーしてソート
    sortedCards = [...originalCards];

    sortedCards.sort((a, b) => {

        const valueA = getCardValue(a, type);
        const valueB = getCardValue(b, type);

        let result;

        // 数値の場合
        if (type === "priority") {

            result = valueA - valueB;

        }

        // 文字列の場合
        else {

            result = String(valueA).localeCompare(
                String(valueB),
                "ja"
            );

        }

        // 降順なら反転
        return order === "desc" ? -result : result;

    });

    // ソート変更後は最初のページへ
    currentPage = 1;

    render();
}

/* =========================================
   2. ページ数の計算
   ========================================= */

function getPageSize() {

    const value = pageSizeSelect.value;

    // allなら全件表示
    if (value === "all") {
        return Math.max(sortedCards.length, 1);
    }

    return Number(value);
}

function getTotalPages() {

    return Math.max(
        1,
        Math.ceil(sortedCards.length / getPageSize())
    );

}

/* =========================================
   3. 表示するカードの決定
   ========================================= */

function getVisibleCards() {

    const pageSize = getPageSize();

    // 現在ページの開始位置
    const start = (currentPage - 1) * pageSize;

    // 現在ページの終了位置
    const end = start + pageSize;

    return sortedCards.slice(start, end);

}

/* =========================================
   4. カードの描画
   ========================================= */

function renderCards() {

    const visibleCards = getVisibleCards();

    /*
        一度一覧を空にして、
        現在のページに必要なカードだけ追加します。
    */

    caseList.replaceChildren();

    visibleCards.forEach(card => {

        caseList.appendChild(card);

    });

}

/* =========================================
   5. ページ番号の描画
   ========================================= */

function renderPageNumbers() {

    const totalPages = getTotalPages();

    pageNumbers.replaceChildren();

    /*
        ページ数が多すぎる場合に備え、
        現在ページの前後を中心に表示します。
    */

    const start = Math.max(1, currentPage - 2);

    const end = Math.min(totalPages, currentPage + 2);

    // 最初のページ
    if (start > 1) {

        createPageButton(1);

        if (start > 2) {
            createDots();
        }

    }

    // 現在ページ付近
    for (let i = start; i <= end; i++) {

        createPageButton(i);

    }

    // 最後のページ
    if (end < totalPages) {

        if (end < totalPages - 1) {
            createDots();
        }

        createPageButton(totalPages);

    }

    // 前へ・次へボタンの状態
    prevButton.disabled = currentPage <= 1;

    nextButton.disabled = currentPage >= totalPages;

    // ページ情報
    pageInfo.textContent =
        `${currentPage} / ${totalPages} ページ`;

}

/*
    ページ番号ボタンを作成
*/

function createPageButton(page) {

    const button = document.createElement("button");

    button.type = "button";

    button.textContent = page;

    // 現在ページならactive
    if (page === currentPage) {

        button.classList.add("active");

        button.setAttribute("aria-current", "page");

    }

    button.addEventListener("click", () => {

        currentPage = page;

        render();

    });

    pageNumbers.appendChild(button);

}

/*
    省略記号を作成
*/

function createDots() {

    const span = document.createElement("span");

    span.textContent = "...";

    span.style.padding = "8px 3px";

    pageNumbers.appendChild(span);

}

/* =========================================
   6. 件数表示
   ========================================= */

function renderResultInfo() {

    const total = sortedCards.length;

    const pageSize = getPageSize();

    const start = total === 0
        ? 0
        : (currentPage - 1) * pageSize + 1;

    const end = Math.min(
        currentPage * pageSize,
        total
    );

    resultInfo.textContent =
        `${total}件中 ${start}～${end}件を表示`;

}

/* =========================================
   7. 全体の描画
   ========================================= */

function render() {

    renderCards();

    renderPageNumbers();

    renderResultInfo();

}

/* =========================================
   8. イベント設定
   ========================================= */

/*
    ソート条件を変更した場合
*/

sortSelect.addEventListener("change", sortCards);

sortOrder.addEventListener("change", sortCards);

/*
    表示件数を変更した場合
*/

pageSizeSelect.addEventListener("change", () => {

    currentPage = 1;

    render();

});

/*
    前のページ
*/

prevButton.addEventListener("click", () => {

    if (currentPage > 1) {

        currentPage--;

        render();

    }

});

/*
    次のページ
*/

nextButton.addEventListener("click", () => {

    if (currentPage < getTotalPages()) {

        currentPage++;

        render();

    }

});

/* =========================================
   9. 初期化
   ========================================= */

// 最初にソートして一覧を表示
sortCards();