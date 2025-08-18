import React, { useState } from 'react';
import axios from 'axios';
import {
  Search,
  DataTable,
  Table,
  TableHead,
  TableRow,
  TableHeader,
  TableBody,
  TableCell,
  Button,
  Header,
  HeaderContainer,
  HeaderName,
  HeaderGlobalAction,
  HeaderGlobalBar,
  Loading,
  Tile,
  Grid,
  Column
} from '@carbon/react';
import { Logout, Download, DocumentAdd, Scale } from '@carbon/icons-react';

const Dashboard = ({ user, setUser }) => {
  const [query, setQuery] = useState('');
  const [searchResults, setSearchResults] = useState([]);
  const [isLoading, setIsLoading] = useState(false);

  const handleSearch = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    
    try {
      const token = localStorage.getItem('token');
      const response = await axios.post(
        'http://localhost:8000/search',
        { query },
        {
          headers: {
            Authorization: `Bearer ${token}`
          }
        }
      );
      
      setSearchResults(response.data.results);
    } catch (err) {
      console.error('Search error:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    setUser(null);
  };

  const handleSummarize = async (documentId) => {
    try {
      const token = localStorage.getItem('token');
      const response = await axios.post(
        `http://localhost:8000/summarize/${documentId}`,
        {},
        {
          headers: {
            Authorization: `Bearer ${token}`
          }
        }
      );
      
      // Update the summary in the search results
      setSearchResults(prevResults => 
        prevResults.map(doc => 
          doc.document_id === documentId 
            ? { ...doc, summary: response.data.summary } 
            : doc
        )
      );
    } catch (err) {
      console.error('Summarization error:', err);
    }
  };

  const headers = [
    {
      key: 'title',
      header: 'Document Title',
    },
    {
      key: 'case_number',
      header: 'Case Number',
    },
    {
      key: 'client_name',
      header: 'Client',
    },
    {
      key: 'judge_name',
      header: 'Judge',
    },
    {
      key: 'actions',
      header: 'Actions',
    },
  ];

  const rows = searchResults.map((doc) => ({
    id: doc.document_id,
    title: doc.title,
    case_number: doc.case_number,
    client_name: doc.client_name,
    judge_name: doc.judge_name,
    summary: doc.summary,
    document_id: doc.document_id,
    file_path: doc.file_path,
  }));

  return (
    <>
      <HeaderContainer
        render={() => (
          <Header aria-label="AN. Zeph and Associates" className="site-header">
            <HeaderName prefix="" className="header-title">
              <Scale size={24} className="law-icon" /> AN. Zeph and Associates Legal Document Search
            </HeaderName>
            <HeaderGlobalBar>
              <HeaderGlobalAction 
                aria-label="Logout" 
                onClick={handleLogout}
                tooltipAlignment="center"
              >
                <Logout size={20} />
              </HeaderGlobalAction>
            </HeaderGlobalBar>
          </Header>
        )}
      />

      <Grid className="dashboard-container" fullWidth>
        <Column lg={16} md={8} sm={4}>
          <h2 className="welcome-text">Welcome, {user?.email}</h2>
          
          <form onSubmit={handleSearch} className="search-form">
            <Search
              labelText="Search"
              placeholder="Search for legal documents..."
              size="lg"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSearch(e)}
            />
            
            <Button
              kind="primary"
              type="submit"
              disabled={isLoading}
              className="search-button"
            >
              {isLoading ? 'Searching...' : 'Search'}
            </Button>
          </form>

          {isLoading && <Loading description="Active loading indicator" withOverlay={true} />}

          {searchResults.length > 0 ? (
            <>
              <DataTable rows={rows} headers={headers}>
                {({ rows, headers, getHeaderProps, getTableProps }) => (
                  <Table {...getTableProps()}>
                    <TableHead>
                      <TableRow>
                        {headers.map((header) => (
                          <TableHeader {...getHeaderProps({ header })}>
                            {header.header}
                          </TableHeader>
                        ))}
                      </TableRow>
                    </TableHead>
                    <TableBody>
                      {rows.map((row) => (
                        <TableRow key={row.id}>
                          {row.cells.map((cell) => {
                            if (cell.info.header === 'actions') {
                              return (
                                <TableCell key={cell.id}>
                                  <Button
                                    kind="ghost"
                                    renderIcon={Download}
                                    iconDescription="Download document"
                                    hasIconOnly
                                    onClick={() => window.open(rows.find(r => r.id === row.id).file_path, '_blank')}
                                  />
                                  <Button
                                    kind="ghost"
                                    renderIcon={DocumentAdd}
                                    iconDescription="Summarize document"
                                    hasIconOnly
                                    onClick={() => handleSummarize(row.id)}
                                  />
                                </TableCell>
                              );
                            }
                            return <TableCell key={cell.id}>{cell.value}</TableCell>;
                          })}
                        </TableRow>
                      ))}
                    </TableBody>
                  </Table>
                )}
              </DataTable>

              {rows.filter(row => row.summary).map(row => (
                <Tile key={`summary-${row.id}`} className="summary-tile">
                  <h4><strong>{row.title}</strong> - Summary</h4>
                  <p>{row.summary}</p>
                </Tile>
              ))}
            </>
          ) : (
            !isLoading && (
              <Tile className="empty-state">
                <h4>No documents found</h4>
                <p>Try a different search query or upload new documents.</p>
              </Tile>
            )
          )}
        </Column>
      </Grid>
    </>
  );
};

export default Dashboard;
